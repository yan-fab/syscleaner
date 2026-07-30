import os
import shutil

from core.utils import (
    console, MARSALA_THEME, QUESTIONARY_STYLE,
    MARSALA, MARSALA_LIGHT, MARSALA_DARK, MARSALA_DEEP,
    GOLD, CREAM, WARM_WHITE, SOFT_GRAY,
    SUCCESS_GREEN, WARNING_AMBER, ERROR_RED, INFO_BLUE,
    format_size, format_gb, format_mb, percentage,
    is_admin, run_powershell, run_powershell_script,
    clear_screen, press_enter_to_continue
)

def uninstall_app(guid: str, name: str) -> tuple[bool, str]:
    try:
        cmd = f'msiexec /x "{guid}" /qn /norestart'
        output = run_powershell(cmd)
        if "erro" in output.lower() or "error" in output.lower():
            return False, f"Falha ao desinstalar {name}: {output}"
        return True, f"{name} desinstalado com sucesso."
    except Exception as e:
        return False, f"Erro ao tentar desinstalar {name}: {str(e)}"

def delete_files(file_paths: list[str]) -> tuple[int, int, float]:
    deleted_count = 0
    failed_count = 0
    bytes_freed = 0.0
    
    for path in file_paths:
        try:
            if os.path.exists(path):
                if os.path.isfile(path) or os.path.islink(path):
                    size = os.path.getsize(path)
                    os.remove(path)
                    bytes_freed += size
                    deleted_count += 1
                else:
                    failed_count += 1
            else:
                failed_count += 1
        except Exception:
            failed_count += 1
            
    return deleted_count, failed_count, float(bytes_freed)

def clean_cache_folder(folder_path: str) -> tuple[bool, float]:
    bytes_freed = 0.0
    try:
        if not os.path.exists(folder_path):
            return False, 0.0
            
        for item in os.listdir(folder_path):
            item_path = os.path.join(folder_path, item)
            try:
                if os.path.isfile(item_path) or os.path.islink(item_path):
                    size = os.path.getsize(item_path)
                    os.remove(item_path)
                    bytes_freed += size
                elif os.path.isdir(item_path):
                    def get_dir_size(start_path):
                        total_size = 0
                        for dirpath, dirnames, filenames in os.walk(start_path):
                            for f in filenames:
                                fp = os.path.join(dirpath, f)
                                if not os.path.islink(fp):
                                    total_size += os.path.getsize(fp)
                        return total_size
                    
                    size = get_dir_size(item_path)
                    shutil.rmtree(item_path)
                    bytes_freed += size
            except Exception:
                continue
                
        return True, float(bytes_freed)
    except Exception:
        return False, float(bytes_freed)

def remove_registry_key(key_path: str) -> tuple[bool, str]:
    try:
        if key_path.count('\\') < 2:
            return False, "Caminho de registro inválido ou muito curto."
            
        script = f'''
        Remove-Item -Path "{key_path}" -Recurse -Force -ErrorAction Stop
        '''
        output = run_powershell_script(script)
        if "error" in output.lower() or "erro" in output.lower():
             return False, f"Falha ao remover a chave de registro: {output}"
        return True, "Chave de registro removida com sucesso."
    except Exception as e:
        return False, f"Erro ao remover a chave de registro: {str(e)}"

def stop_and_remove_service(service_name: str) -> tuple[bool, str]:
    try:
        script = f'''
        Stop-Service -Name "{service_name}" -Force -ErrorAction SilentlyContinue
        sc.exe delete "{service_name}"
        '''
        output = run_powershell_script(script)
        if "FAILED" in output or "erro" in output.lower() or "error" in output.lower():
             return False, f"Falha ao remover o serviço {service_name}: {output}"
        return True, f"Serviço {service_name} removido com sucesso."
    except Exception as e:
        return False, f"Erro ao remover serviço {service_name}: {str(e)}"

def clean_temp_files() -> tuple[float, list[str]]:
    temp_folders = [
        os.environ.get('TEMP', ''),
        r'C:\Windows\Temp',
        r'C:\Windows\Prefetch'
    ]
    
    total_freed = 0.0
    errors = []
    
    for folder in temp_folders:
        if not folder or not os.path.exists(folder):
            continue
            
        success, freed = clean_cache_folder(folder)
        total_freed += freed
        if not success:
            errors.append(f"Não foi possível limpar completamente a pasta: {folder}")
            
    return float(total_freed), errors
