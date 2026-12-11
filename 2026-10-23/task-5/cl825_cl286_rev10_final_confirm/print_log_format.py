from check_inputs import NEW, textlines
for num, line in enumerate(textlines(NEW/'cl286_controller.py'), 1):
    if 46 <= num <= 95:
        print(f'{num:4} {line}')
