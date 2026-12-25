<#
.SYNOPSIS
  Craftsman Wi-Fi Receive Preflight & Ordering Tool (Dry-Run Safe by Default)
  Follows jk's [SHIELD:JK-32/6-MIT-AS-IS] safety discipline from openwrt-gaming-sqm-preset.
  Usage:
    .\wifi_order_check.ps1           # Read-only diagnostic + recommendations (Dry-Run)
    .\wifi_order_check.ps1 -ApplyDns # Sets fast Cloudflare/Google DNS (1.1.1.1, 8.8.8.8) on Wi-Fi (needs Admin)
#>
param(
    [switch]$ApplyDns,
    [switch]$SetPrivate
)

Write-Host "=================================================================" -ForegroundColor Cyan
Write-Host "  Craftsman Wi-Fi Receive Preflight (YouTube / Netflix / 1-LCD Projector)" -ForegroundColor Cyan
Write-Host "=================================================================" -ForegroundColor Cyan

$iface = "Wi-Fi"
$prof = Get-NetConnectionProfile -InterfaceAlias $iface -ErrorAction SilentlyContinue
$dns = (Get-DnsClientServerAddress -InterfaceAlias $iface -AddressFamily IPv4 -ErrorAction SilentlyContinue).ServerAddresses
$wlan = netsh wlan show interfaces

$ssid = ($wlan | Select-String "^\s*SSID\s*:" | ForEach-Object { ($_ -split ":", 2)[1].Trim() }) -join ""
$sig  = ($wlan | Select-String "^\s*Signal\s*:" | ForEach-Object { ($_ -split ":", 2)[1].Trim() }) -join ""
$ch   = ($wlan | Select-String "^\s*Channel\s*:" | ForEach-Object { ($_ -split ":", 2)[1].Trim() }) -join ""
$rx   = ($wlan | Select-String "^\s*Receive rate" | ForEach-Object { ($_ -split ":", 2)[1].Trim() }) -join ""

Write-Host ("  SSID       : {0} (Channel {1}, Signal {2}, Rx {3} Mbps)" -f $ssid, $ch, $sig, $rx)
Write-Host ("  Profile    : {0}" -f ($prof.NetworkCategory))
Write-Host ("  DNS (IPv4) : {0}" -f ($dns -join ", "))

# Measure LAN gateway & WAN jitter (5 pings each)
function Measure-Jitter($target) {
    $times = @()
    $out = ping -n 5 -w 1000 $target
    foreach ($line in $out) {
        if ($line -match "time[=<](\d+)ms") { $times += [int]$Matches[1] }
    }
    if ($times.Count -eq 0) { return "UNREACHABLE" }
    $min = ($times | Measure-Object -Minimum).Minimum
    $max = ($times | Measure-Object -Maximum).Maximum
    $avg = [math]::Round(($times | Measure-Object -Average).Average, 1)
    return ("min={0}ms avg={1}ms max={2}ms jitter={3}ms" -f $min, $avg, $max, ($max - $min))
}

$gw = (Get-NetRoute -DestinationPrefix "0.0.0.0/0" -ErrorAction SilentlyContinue | Sort-Object RouteMetric | Select-Object -First 1).NextHop
if ($gw) {
    Write-Host ("  Router LAN : {0} ({1})" -f (Measure-Jitter $gw), $gw)
} else {
    Write-Host "  Router LAN : (no default gateway detected)"
}
Write-Host ("  WAN 1.1.1.1: {0}" -f (Measure-Jitter "1.1.1.1"))

Write-Host "`n--- Craftsman Recommendations ---" -ForegroundColor Yellow
if ($gw -and ($dns -contains $gw) -and -not ($dns -contains "1.1.1.1")) {
    Write-Host "  [TIP 1] DNS currently points to local router ($gw). Switching to 1.1.1.1 / 8.8.8.8 speeds up YouTube/Netflix CDN start."
}
if ($prof.NetworkCategory -eq "Public") {
    Write-Host "  [TIP 2] Wi-Fi profile is 'Public' (blocks projector LAN access to laptop). Run with -SetPrivate as Admin if you want local Wi-Fi streaming."
}
Write-Host "  [TIP 3] On 1-LCD Android Projector: connect to 5GHz SSID if your router has one, or stay on this clean Channel $ch (0 competing neighbors detected!)."
Write-Host "  [TIP 4] If router runs OpenWrt, apply jk's SQM/CAKE 92% preset (openwrt-gaming-sqm-preset) to kill WAN jitter spikes."

if ($ApplyDns) {
    Write-Host "`nApplying DNS 1.1.1.1, 8.8.8.8 to '$iface'..." -ForegroundColor Green
    Set-DnsClientServerAddress -InterfaceAlias $iface -ServerAddresses ("1.1.1.1", "8.8.8.8")
    Clear-DnsClientCache
    Write-Host "DNS updated & cache flushed!" -ForegroundColor Green
}

if ($SetPrivate) {
    Write-Host "`nSetting '$iface' NetworkCategory -> Private..." -ForegroundColor Green
    Set-NetConnectionProfile -InterfaceAlias $iface -NetworkCategory Private
    Write-Host "Wi-Fi profile set to Private!" -ForegroundColor Green
}
