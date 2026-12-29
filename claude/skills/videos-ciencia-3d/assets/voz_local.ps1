# Gera voz LOCAL (sem internet, sem custo) com a voz pt-BR do Windows.
# Uso: powershell -File voz_local.ps1 -Texto "frase" -Saida C:\tmp\x\voz.wav [-Rate 1]
param([Parameter(Mandatory)][string]$Texto,[Parameter(Mandatory)][string]$Saida,[int]$Rate=1)
Add-Type -AssemblyName System.Speech
$s = New-Object System.Speech.Synthesis.SpeechSynthesizer
$s.SelectVoice('Microsoft Maria Desktop'); $s.Rate=$Rate; $s.Volume=100
$s.SetOutputToWaveFile($Saida); $s.Speak($Texto); $s.Dispose()
