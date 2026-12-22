# Compile the watch firmware, upload it through the programming jig and set the clock from this PC.
#   .\flash.ps1                      binaryWatch: compile, upload, set the time
#   .\flash.ps1 -Port COM5           give the port (default: the CP2102N, if there is exactly one)
#   .\flash.ps1 -CompileOnly         compile only (no watch needed)
#   .\flash.ps1 -NoSync              upload without setting the time
#   .\flash.ps1 -Sketch simpleTime   upload the old firmware instead (it has no time sync)
# Needs arduino-cli with the MiniCore board package, and Python with pyserial for the time sync.
param(
    [string]$Port,
    [string]$Sketch = "binaryWatch",
    [switch]$CompileOnly,
    [switch]$NoSync
)
$ErrorActionPreference = "Stop"

# Board settings from the header of the sketch: 328P, internal 1 MHz, BOD 1.8 V, UART0 bootloader, EEPROM kept.
$Fqbn = "MiniCore:avr:328:clock=1MHz_internal,BOD=1v8,eeprom=keep,LTO=Os,variant=modelP,bootloader=uart0,baudrate=default"
$Sw = (Resolve-Path (Join-Path $PSScriptRoot "..\..\watch\SW")).Path
$Build = Join-Path $env:TEMP "watch_build_$Sketch"

$Cli = Get-Command arduino-cli -ErrorAction SilentlyContinue
if ($Cli) { $Cli = $Cli.Source } else { $Cli = "C:\Users\yatha\Agents\Tools\arduino-cli\arduino-cli.exe" }
if (-not (Test-Path $Cli)) { throw "arduino-cli not found. Install it and the MiniCore board package (see README.md)." }

# -DWIRE_TIMEOUT turns on MiniCore's I2C timeout, so a stuck RTC bus cannot hang the watch awake.
& $Cli compile -b $Fqbn --libraries (Join-Path $Sw "libraries") --build-path $Build `
    --build-property "compiler.c.extra_flags=-DWIRE_TIMEOUT" `
    --build-property "compiler.cpp.extra_flags=-DWIRE_TIMEOUT" (Join-Path $Sw $Sketch)
if ($LASTEXITCODE -ne 0) { throw "Compile failed." }
if ($CompileOnly) { exit 0 }

if (-not $Port) {
    $Port = (& python -c "import sys; sys.path.insert(0, r'$PSScriptRoot'); import sync_time; print(sync_time.find_port())").Trim()
    if ($LASTEXITCODE -ne 0 -or -not $Port) { throw "Could not find the jig's serial port. Give -Port COMx." }
}
Write-Host "Uploading $Sketch on $Port ..."
& $Cli upload -b $Fqbn -p $Port --input-dir $Build
if ($LASTEXITCODE -ne 0) { throw "Upload failed. Check the port, the battery, the lid and the three 0-ohm links R6-R8 on the programmer." }

if (-not $NoSync -and $Sketch -eq "binaryWatch") {
    & python (Join-Path $PSScriptRoot "sync_time.py") --port $Port
    if ($LASTEXITCODE -ne 0) { throw "Upload worked, but the time sync failed. Run sync_time.py again." }
}
