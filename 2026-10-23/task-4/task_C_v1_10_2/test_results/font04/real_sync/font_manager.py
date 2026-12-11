def _get_fontconfig_fonts():
    a = subprocess.check_output(['fc-list', '--help'])
    b = subprocess.check_output(['fc-list', '--version'])
    return a, b
