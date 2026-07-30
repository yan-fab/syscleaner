import os
import json
import time

from core.utils import (
    console, MARSALA_THEME, QUESTIONARY_STYLE,
    MARSALA, MARSALA_LIGHT, MARSALA_DARK, MARSALA_DEEP,
    GOLD, CREAM, WARM_WHITE, SOFT_GRAY,
    SUCCESS_GREEN, WARNING_AMBER, ERROR_RED, INFO_BLUE,
    format_size, format_gb, format_mb, percentage,
    is_admin, run_powershell, run_powershell_script,
    clear_screen, press_enter_to_continue
)

def scan_disk_info() -> dict:
    try:
        script = '''
        $vol = Get-WmiObject Win32_LogicalDisk -Filter "DeviceID='C:'"
        $disk = Get-PhysicalDisk | Select-Object -First 1
        $result = @{
            model = $disk.FriendlyName
            total_bytes = [long]$vol.Size
            free_bytes = [long]$vol.FreeSpace
        }
        $result | ConvertTo-Json -Compress
        '''
        output = run_powershell_script(script)
        if output:
            data = json.loads(output)
            total = data.get('total_bytes', 0)
            free = data.get('free_bytes', 0)
            used = total - free
            return {
                'model': data.get('model', 'Desconhecido'),
                'total_bytes': total,
                'free_bytes': free,
                'used_bytes': used
            }
    except Exception as e:
        pass
    return {'model': 'Erro', 'total_bytes': 0, 'free_bytes': 0, 'used_bytes': 0}

def scan_folder_sizes(folders: list[str]) -> list[dict]:
    results = []
    try:
        paths = ",".join([f"'{f}'" for f in folders])
        script = f'''
        $folders = @({paths})
        $results = @()
        foreach ($f in $folders) {{
            if (Test-Path $f) {{
                $size = (Get-ChildItem -LiteralPath $f -Recurse -Force -ErrorAction SilentlyContinue | Measure-Object -Property Length -Sum).Sum
                if ($null -eq $size) {{ $size = 0 }}
                $results += @{{ path = $f; size_bytes = $size }}
            }} else {{
                $results += @{{ path = $f; size_bytes = 0 }}
            }}
        }}
        $results | ConvertTo-Json -Compress -Depth 2
        '''
        output = run_powershell_script(script)
        if output:
            data = json.loads(output)
            if isinstance(data, dict):
                data = [data]
            for item in data:
                results.append({
                    'path': item.get('path', ''),
                    'size_bytes': item.get('size_bytes', 0),
                    'size_display': format_size(item.get('size_bytes', 0))
                })
    except Exception:
        pass
    return results

def scan_installed_apps() -> list[dict]:
    try:
        script = '''
        $paths = @(
            "HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*",
            "HKLM:\\SOFTWARE\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*",
            "HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*"
        )
        $apps = @()
        foreach ($path in $paths) {
            $keys = Get-ItemProperty $path -ErrorAction SilentlyContinue
            foreach ($key in $keys) {
                if ($key.DisplayName -and -not $key.SystemComponent) {
                    $size = 0
                    if ($key.EstimatedSize) { $size = $key.EstimatedSize / 1024 }
                    $apps += @{
                        name = $key.DisplayName
                        version = $key.DisplayVersion
                        size_mb = $size
                        publisher = $key.Publisher
                        uninstall_string = $key.UninstallString
                        guid = $key.PSChildName
                        reg_path = $key.PSPath
                    }
                }
            }
        }
        $apps | ConvertTo-Json -Compress -Depth 2
        '''
        output = run_powershell_script(script)
        if output:
            data = json.loads(output)
            if isinstance(data, dict):
                data = [data]
            apps = []
            for item in data:
                apps.append({
                    'name': str(item.get('name', '')),
                    'version': str(item.get('version', '')),
                    'size_mb': float(item.get('size_mb', 0)),
                    'publisher': str(item.get('publisher', '')),
                    'uninstall_string': str(item.get('uninstall_string', '')),
                    'guid': str(item.get('guid', '')),
                    'reg_path': str(item.get('reg_path', ''))
                })
            apps.sort(key=lambda x: x['size_mb'], reverse=True)
            return apps
    except Exception:
        pass
    return []

def scan_large_files(search_paths: list[str], min_size_mb: int = 50) -> list[dict]:
    try:
        paths = ",".join([f"'{p}'" for p in search_paths])
        min_bytes = min_size_mb * 1024 * 1024
        script = f'''
        $paths = @({paths})
        $min_bytes = {min_bytes}
        $results = @()
        foreach ($p in $paths) {{
            if (Test-Path $p) {{
                $files = Get-ChildItem -Path $p -Recurse -File -ErrorAction SilentlyContinue | Where-Object {{ $_.Length -gt $min_bytes }} | Sort-Object Length -Descending | Select-Object -First 50
                foreach ($f in $files) {{
                    $results += @{{
                        name = $f.Name
                        extension = $f.Extension
                        size_bytes = $f.Length
                        path = $f.FullName
                    }}
                }}
            }}
        }}
        $results = $results | Sort-Object size_bytes -Descending | Select-Object -First 50
        $results | ConvertTo-Json -Compress -Depth 2
        '''
        output = run_powershell_script(script)
        if output:
            data = json.loads(output)
            if isinstance(data, dict):
                data = [data]
            files = []
            for item in data:
                files.append({
                    'name': str(item.get('name', '')),
                    'extension': str(item.get('extension', '')),
                    'size_bytes': int(item.get('size_bytes', 0)),
                    'size_display': format_size(int(item.get('size_bytes', 0))),
                    'path': str(item.get('path', ''))
                })
            return files
    except Exception:
        pass
    return []

def scan_temp_caches() -> list[dict]:
    local_app_data = os.environ.get('LOCALAPPDATA', '')
    app_data = os.environ.get('APPDATA', '')
    temp = os.environ.get('TEMP', '')
    win_temp = r'C:\Windows\Temp'
    prefetch = r'C:\Windows\Prefetch'
    
    known_caches = [
        {'path': temp, 'category': 'system', 'name': 'Temp do Usuário'},
        {'path': win_temp, 'category': 'system', 'name': 'Temp do Windows'},
        {'path': prefetch, 'category': 'system', 'name': 'Prefetch'},
        {'path': os.path.join(local_app_data, 'Google', 'Chrome', 'User Data', 'Default', 'Cache'), 'category': 'browser', 'name': 'Chrome Cache'},
        {'path': os.path.join(local_app_data, 'Microsoft', 'Edge', 'User Data', 'Default', 'Cache'), 'category': 'browser', 'name': 'Edge Cache'},
        {'path': os.path.join(local_app_data, 'Spotify', 'Storage'), 'category': 'apps', 'name': 'Spotify Cache'},
        {'path': os.path.join(app_data, 'discord', 'Cache'), 'category': 'apps', 'name': 'Discord Cache'},
        {'path': os.path.join(local_app_data, 'Roblox', 'Versions'), 'category': 'apps', 'name': 'Roblox Cache'},
        {'path': r'C:\Program Files (x86)\Steam\appcache', 'category': 'apps', 'name': 'Steam Cache'},
        {'path': os.path.join(local_app_data, 'pip', 'cache'), 'category': 'dev', 'name': 'Pip Cache'},
        {'path': os.path.join(app_data, 'npm-cache'), 'category': 'dev', 'name': 'NPM Cache'},
        {'path': os.path.join(os.path.expanduser('~'), '.nuget', 'packages'), 'category': 'dev', 'name': 'NuGet Cache'},
    ]
    
    results = []
    for cache in known_caches:
        if os.path.exists(cache['path']):
            try:
                sizes = scan_folder_sizes([cache['path']])
                if sizes:
                    size_bytes = sizes[0]['size_bytes']
                    results.append({
                        'name': cache['name'],
                        'path': cache['path'],
                        'size_bytes': size_bytes,
                        'size_display': sizes[0]['size_display'],
                        'category': cache['category']
                    })
            except Exception:
                pass
    return results

def scan_orphan_registry() -> list[dict]:
    try:
        script = '''
        $paths = @(
            "HKLM:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*",
            "HKLM:\\SOFTWARE\\WOW6432Node\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*",
            "HKCU:\\SOFTWARE\\Microsoft\\Windows\\CurrentVersion\\Uninstall\\*"
        )
        $orphans = @()
        foreach ($path in $paths) {
            $keys = Get-ItemProperty $path -ErrorAction SilentlyContinue
            foreach ($key in $keys) {
                if ($key.InstallLocation -and -not (Test-Path $key.InstallLocation)) {
                    $orphans += @{
                        name = $key.DisplayName
                        key_path = $key.PSPath
                        install_location = $key.InstallLocation
                    }
                }
            }
        }
        $orphans | ConvertTo-Json -Compress -Depth 2
        '''
        output = run_powershell_script(script)
        if output:
            data = json.loads(output)
            if isinstance(data, dict):
                data = [data]
            orphans = []
            for item in data:
                orphans.append({
                    'name': str(item.get('name', 'Desconhecido')),
                    'key_path': str(item.get('key_path', '')).replace('Microsoft.PowerShell.Core\\Registry::', ''),
                    'install_location': str(item.get('install_location', ''))
                })
            return orphans
    except Exception:
        pass
    return []

def scan_disk_health() -> dict:
    try:
        script = '''
        $disk = Get-PhysicalDisk | Select-Object -First 1
        $vol = Get-Volume -DriveLetter C -ErrorAction SilentlyContinue
        $errors = Get-EventLog -LogName System -Source "Disk", "Ntfs" -EntryType Error -Newest 5 -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Message
        if ($null -eq $errors) { $errors = @() }
        
        $result = @{
            smart_status = $disk.HealthStatus
            volume_status = if ($vol) { $vol.HealthStatus } else { "Unknown" }
            disk_errors = $errors
            model = $disk.FriendlyName
            media_type = $disk.MediaType
        }
        $result | ConvertTo-Json -Compress
        '''
        output = run_powershell_script(script)
        if output:
            data = json.loads(output)
            return {
                'smart_status': str(data.get('smart_status', 'Desconhecido')),
                'volume_status': str(data.get('volume_status', 'Desconhecido')),
                'disk_errors': data.get('disk_errors', []),
                'model': str(data.get('model', 'Desconhecido')),
                'media_type': str(data.get('media_type', 'Desconhecido'))
            }
    except Exception:
        pass
    return {'smart_status': 'Desconhecido', 'volume_status': 'Desconhecido', 'disk_errors': [], 'model': 'Desconhecido', 'media_type': 'Desconhecido'}
