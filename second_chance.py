def second_chance_page_replacement(reference, frames_count):
    frames = []
    ref_bits = []
    history = []
    page_faults = 0
    pointer = 0

    for i, page in enumerate(reference):
        if page in frames:
            idx = frames.index(page)
            ref_bits[idx] = 1
        else:
            page_faults += 1

            if len(frames) < frames_count:
                frames.append(page)
                ref_bits.append(1)
            else:
                while True:
                    if ref_bits[pointer] == 0:
                        frames[pointer] = page
                        ref_bits[pointer] = 1
                        pointer = (pointer + 1) % frames_count
                        break
                    else:
                        ref_bits[pointer] = 0
                        pointer = (pointer + 1) % frames_count

        # ⭐ 關鍵：每 N 次存取，模擬 OS 清除 R bit
        if i % frames_count == 0:
            ref_bits = [0] * len(ref_bits)

        history.append(frames.copy())

    return history, page_faults
