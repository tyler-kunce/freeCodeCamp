pieces = ['Carnival Overture', 'Song to the Moon', 'Silent Woods']
# print(f'Opening piece: {pieces[0]}')
# print(f'Closing piece: {pieces[-1]}')
# print(f'Number of pieces: {len(pieces)}')

pieces.append('Slavonic Dance No. 8')
pieces.insert(-1, 'Slavonic Dance No. 1')
extra_pieces = ['Serenade for Strings', 'Cello Concerto in B Minor']
pieces.extend(extra_pieces)
pieces.remove('Song to the Moon')
removed_piece = pieces.pop()
# print(f'Removed from the program: {removed_piece}')

pieces[1] = 'Romance for Violin'
print(pieces)


def find_piece(piece, program):
    if piece in program:
        # print(f'{piece} is piece number {program.index(piece) + 1}.')
        return f'{piece} is piece number {program.index(piece) + 1}.'
    # print(f'{piece} is not in the program.')
    return f'{piece} is not in the program.'

# print(find_piece('Serenade for Strings', pieces))
# print(find_piece('Stabat Mater', pieces))

half = len(pieces) // 2
before_intermission = pieces[:half]
# print(f'Before intermission: {before_intermission}')
after_intermission = pieces[half:]
# print(f'After intermission: {after_intermission}')

opening, *middle, closing = pieces
print(opening)
print(middle)
print(closing)

printed_program = pieces
pieces.append('Humoresque No. 7')
print(printed_program)