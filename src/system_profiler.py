import platform
import shutil
import subprocess
import psutil

def run_version_command(command):
    executable = shutil.which(command[0])
    if not executable:
        return {
            "installed": False,
            "version": None
        }
    try:
        result = subprocess.run([executable, *command[1:]],
                                capture_output=True,
                                text=True,
                                check=True,
                                timeout=10
        )

        output = (
            result.stdout.strip() or result.stderr.strip()
        )

        return {
            "installed": True,
            "version": output.splitlines()[0][:300]
            if output else "Version not found"
        }
    except (subprocess.TimeoutExpired, OSError):
        return {
            "installed": True,
            "version": "Unable to execute command"
        }

def collect_system_info():
    info = {
        "operating_system": {
            "system": platform.system(),
            "release": platform.release(),
            "version": platform.version(),
            "architecture": platform.machine()
        },

        "hardware": {
            "cpu_count": psutil.cpu_count(),
            "total_ram_gb": round(
                psutil.virtual_memory().total / (1024 ** 3), 2
            )
        },

        "runtimes": {
            "python": {
                "installed": True,
                "version": platform.python_version()
            },


            "g++": run_version_command(["g++", "--version"]),
            "clang++": run_version_command(["clang++", "--version"]),
            "gcc": run_version_command(["gcc", "--version"]),
            "rustc": run_version_command(["rustc", "--version"])
        }
    }
    return info

def final_system_info(info):
    lines = []

    os_info = info["operating_system"]
    hardware = info["hardware"]

    lines.append("OPERATING SYSTEM")
    lines.append(
        f'{os_info["system"]} {os_info["release"]}'
    )
    lines.append(f'Architecture: {os_info["architecture"]}')

    lines.append("\nHARDWARE")
    lines.append(f'CPU cores: {hardware["cpu_count"]}')
    lines.append(f'RAM: {hardware["total_ram_gb"]} GB')

    lines.append("\nAVAILABLE RUNTIMES AND COMPILERS")

    for name, runtime in info["runtimes"].items():
        status = (
            f'Installed ({runtime["version"]})'
            if runtime["installed"]
            else "Not installed"
        )

        lines.append(f"{name}: {status}")

    return "\n".join(lines)
