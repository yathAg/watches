"""Write a Bambu Studio project 3MF: one object made of parts, each part on its own filament slot.

Why: BoilerMAKER prints multi-colour only from files whose colours are already assigned in
Bambu Studio. A generic 3MF (core-spec basematerials colours) opens there as one colour, because
Bambu stores colour as a per-part `extruder` (= filament slot) in Metadata/model_settings.config
and the slot colours in Metadata/project_settings.config.

Printer/process settings are copied from TEMPLATE (a project saved by Bambu Studio 2.x on this
machine, single filament) and every per-filament setting is widened to len(filaments) entries.
The technician can switch printer preset on open; part->filament assignments survive that.
"""
import glob
import json
import uuid
import zipfile
from pathlib import Path

import numpy as np

TEMPLATE = Path(__file__).with_name("bambu_template.3mf")   # copy of hollow_cube/print/closed_hollow_cube_33mm_V1.3mf
BBL_FILAMENT_PROFILES = r"C:/Program Files/Bambu Studio/resources/profiles/BBL/filament/*.json"
BED = 256.0                     # A1 / X1 / P1 bed is 256 x 256
EDGE = 5.0                      # object left edge from bed edge; purge tower goes in the free strip right of it
TOWER_GAP = 12.0                # object right edge -> purge tower

# per-filament keys that are not in the filament profile JSONs
EXTRA_FILAMENT_KEYS = {
    "filament_colour", "filament_colour_type", "filament_ids", "filament_is_mixed", "filament_map",
    "filament_multi_colour", "filament_nozzle_map", "filament_volume_map", "default_filament_colour",
    "filament_mixed_components", "filament_mixed_gradient", "filament_mixed_gradient_curve",
    "filament_mixed_gradient_per_part", "filament_mixed_gradient_range",
    "filament_mixed_sublayer_ratios"}

NS = ('xmlns="http://schemas.microsoft.com/3dmanufacturing/core/2015/02" '
      'xmlns:BambuStudio="http://schemas.bambulab.com/package/2021" '
      'xmlns:p="http://schemas.microsoft.com/3dmanufacturing/production/2015/06" '
      'requiredextensions="p"')


def _filament_keys():
    keys = set(EXTRA_FILAMENT_KEYS)
    for f in glob.glob(BBL_FILAMENT_PROFILES):
        try:
            keys |= set(json.load(open(f, encoding="utf-8")))
        except (ValueError, OSError):
            pass
    return keys


def project_settings(colours, tower_xy):
    """Template settings widened to n filaments (all copies of the template's PLA)."""
    ps = json.loads(zipfile.ZipFile(TEMPLATE).read("Metadata/project_settings.config"))
    n = len(colours)
    for k in _filament_keys():
        v = ps.get(k)
        if isinstance(v, list) and len(v) == 1:
            ps[k] = v * n
    ps["filament_colour"] = [c[:7].upper() for c in colours]
    ps["filament_self_index"] = [str(i + 1) for i in range(n)]
    ps["filament_map"] = ["1"] * n
    flush = ps.get("flush_volumes_vector", ["140", "140"])[0]
    ps["flush_volumes_matrix"] = ["0" if i == j else flush for i in range(n) for j in range(n)]
    ps["wipe_tower_x"], ps["wipe_tower_y"] = [f"{tower_xy[0]:.1f}"], [f"{tower_xy[1]:.1f}"]
    return json.dumps(ps, indent=4)


def _mesh_xml(oid, verts, tris):
    vs = "\n".join(f'     <vertex x="{x:.4f}" y="{y:.4f}" z="{z:.4f}"/>' for x, y, z in verts)
    ts = "\n".join(f'     <triangle v1="{a}" v2="{b}" v3="{c}"/>' for a, b, c in tris)
    return (f'  <object id="{oid}" p:UUID="{uuid.uuid4()}" type="model">\n   <mesh>\n    <vertices>\n'
            f'{vs}\n    </vertices>\n    <triangles>\n{ts}\n    </triangles>\n   </mesh>\n  </object>')


def write(path, name, parts, colours):
    """parts: [(part_name, manifold, filament_slot 1-based)], colours: ['#RRGGBB', ...] per slot.

    Mesh is centred on the object origin like Bambu does; the build item puts the object EDGE
    from the bed's left edge, centred in Y, bottom on z = 0, and the purge tower to its right.
    """
    meshes = []
    for pname, m, slot in parts:
        mesh = m.to_mesh()
        meshes.append((pname, np.asarray(mesh.vert_properties)[:, :3].astype(float),
                       np.asarray(mesh.tri_verts), slot))
    allv = np.vstack([v for _, v, _, _ in meshes])
    lo, hi = allv.min(0), allv.max(0)
    ctr = (lo + hi) / 2
    obj_id = len(meshes) + 1
    sub = [_mesh_xml(i + 1, v - ctr, t) for i, (_, v, t, _) in enumerate(meshes)]
    sub_model = (f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
                 ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n <resources>\n'
                 + "\n".join(sub) + "\n </resources>\n <build/>\n</model>\n")
    comps = "\n".join(f'    <component p:path="/3D/Objects/object_1.model" objectid="{i + 1}" '
                      f'p:UUID="{uuid.uuid4()}" transform="1 0 0 0 1 0 0 0 1 0 0 0"/>'
                      for i in range(len(meshes)))
    zc = ctr[2] - lo[2]
    w = hi[0] - lo[0]
    item_tf = f"1 0 0 0 1 0 0 0 1 {EDGE + w / 2:.4f} {BED / 2} {zc:.4f}"
    tower_xy = (EDGE + w + TOWER_GAP, BED / 2 - 40)
    if len(colours) == 1:          # one filament: no purge tower is printed, so it may sit anywhere
        tower_xy = (min(tower_xy[0], BED - 40), tower_xy[1])
    assert tower_xy[0] + 35 + 3 < BED, "no room for the purge tower"
    main = (f'<?xml version="1.0" encoding="UTF-8"?>\n<model unit="millimeter" xml:lang="en-US" {NS}>\n'
            ' <metadata name="Application">BambuStudio-02.08.02.61</metadata>\n'
            ' <metadata name="BambuStudio:3mfVersion">1</metadata>\n'
            f' <metadata name="Title">{name}</metadata>\n <resources>\n'
            f'  <object id="{obj_id}" p:UUID="{uuid.uuid4()}" type="model">\n   <components>\n{comps}\n'
            '   </components>\n  </object>\n </resources>\n'
            f' <build p:UUID="{uuid.uuid4()}">\n  <item objectid="{obj_id}" p:UUID="{uuid.uuid4()}" '
            f'transform="{item_tf}" printable="1"/>\n </build>\n</model>\n')
    part_cfg = "\n".join(
        f'    <part id="{i + 1}" subtype="normal_part">\n'
        f'      <metadata key="name" value="{pname}"/>\n'
        '      <metadata key="matrix" value="1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1"/>\n'
        f'      <metadata key="extruder" value="{slot}"/>\n'
        f'      <mesh_stat face_count="{len(t)}" edges_fixed="0" degenerate_facets="0" '
        'facets_removed="0" facets_reversed="0" backwards_edges="0"/>\n    </part>'
        for i, (pname, _, t, slot) in enumerate(meshes))
    n = len(colours)
    model_settings = (
        '<?xml version="1.0" encoding="UTF-8"?>\n<config>\n'
        f'  <object id="{obj_id}">\n    <metadata key="name" value="{name}"/>\n'
        '    <metadata key="extruder" value="1"/>\n'
        f'{part_cfg}\n  </object>\n  <plate>\n'
        '    <metadata key="plater_id" value="1"/>\n    <metadata key="plater_name" value=""/>\n'
        '    <metadata key="locked" value="false"/>\n'
        '    <metadata key="filament_map_mode" value="Auto For Flush"/>\n'
        f'    <metadata key="filament_maps" value="{" ".join(["1"] * n)}"/>\n'
        f'    <metadata key="filament_volume_maps" value="{" ".join(["0"] * n)}"/>\n'
        f'    <model_instance>\n      <metadata key="object_id" value="{obj_id}"/>\n'
        '      <metadata key="instance_id" value="0"/>\n'
        '      <metadata key="identify_id" value="100"/>\n    </model_instance>\n  </plate>\n'
        f'  <assemble>\n   <assemble_item object_id="{obj_id}" instance_id="0" '
        f'transform="{item_tf}" offset="0 0 0" />\n  </assemble>\n</config>\n')
    ct = ('<?xml version="1.0" encoding="UTF-8"?>\n<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">\n'
          ' <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>\n'
          ' <Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/>\n'
          ' <Default Extension="png" ContentType="image/png"/>\n'
          ' <Default Extension="gcode" ContentType="text/x.gcode"/>\n</Types>\n')
    rel = ('<?xml version="1.0" encoding="UTF-8"?>\n<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">\n'
           ' <Relationship Target="{}" Id="rel-1" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/>\n'
           '</Relationships>\n')
    with zipfile.ZipFile(path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", ct)
        z.writestr("_rels/.rels", rel.format("/3D/3dmodel.model"))
        z.writestr("3D/3dmodel.model", main)
        z.writestr("3D/_rels/3dmodel.model.rels", rel.format("/3D/Objects/object_1.model"))
        z.writestr("3D/Objects/object_1.model", sub_model)
        z.writestr("Metadata/model_settings.config", model_settings)
        z.writestr("Metadata/project_settings.config", project_settings(colours, tower_xy))
