"""Storage adapter for the frozen scalar read config; not a preprocessing change."""
def starting_frame(config, directory_count):
    if type(directory_count) is not int or directory_count != 1:
        raise ValueError('only the bound one-directory SceneView is supported')
    value = config['starting_frame']
    if type(value) is not int or value < 0:
        raise ValueError('frozen single-directory starting_frame must be a nonnegative scalar integer')
    return value
