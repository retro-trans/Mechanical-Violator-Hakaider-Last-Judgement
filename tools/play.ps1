param([string]$Folder='work/output',[string]$Route='newgame',[string]$Out=('run-'+(Get-Date -Format yyyyMMdd-HHmmss)))
$bios = Join-Path $env:APPDATA 'StrikerX3\Ymir\roms\ipl\Bios Saturn 1.01 (J) [!].bin'
$play = Join-Path $HOME '.codex\skills\ymir-ai\scripts\play.py'
if (!(Test-Path $play)) {$play='M:/Moved/.codex/skills/ymir-ai/scripts/play.py'}
$image = (Get-ChildItem $Folder/*.cue).FullName
$extra = @()
if ($Route -ne 'boot') {$extra=@('--replay',"docs/$Route.txt")}
py -3.11 -B -u $play --runner work/emulator/Ymir/ymir-headless.exe --bios $bios --out "work/ui/$Out" @extra $image
