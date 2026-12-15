def read_spe(file_name):

    with open(file_name, "r") as f:
        lines = f.readlines()

    # Find the DATA section
    data_index = next(
        i for i, line in enumerate(lines)
        if line.strip() == "$DATA:"
    )

    # First line after $DATA contains the channel range
    first_channel, last_channel = map(
        int, lines[data_index + 1].split()
    )

    # Read counts
    counts = [
        int(line.strip())
        for line in lines[data_index + 2:data_index + 3 + last_channel - first_channel]
        ] 

    return counts
