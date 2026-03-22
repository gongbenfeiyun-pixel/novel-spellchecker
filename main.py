def spell_checker(file_path):
    # Common Chinese typos dictionary
    common_typos = {
        '发': '法',
        '念': '年',
        '可以': '可以',
        '其实': '其實',
    }

    with open(file_path, 'r', encoding='utf-8') as file:
        text = file.read()

    # Check for typos
    for typo, correct in common_typos.items():
        if typo in text:
            print(f'Typo found: {typo}, suggested correction: {correct}')

# Example usage
spell_checker('input.txt')
