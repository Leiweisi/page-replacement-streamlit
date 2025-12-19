def lru_page_replacement(reference, frames_count):
    frames = []
    history = []
    page_faults = 0

    for i, page in enumerate(reference):
        if page not in frames:
            page_faults += 1
            if len(frames) < frames_count:
                frames.append(page)
            else:
                oldest = float('inf')
                victim = 0
                for fi, fpage in enumerate(frames):
                    last_use = -1
                    for j in range(i-1, -1, -1):
                        if reference[j] == fpage:
                            last_use = j
                            break
                    if last_use < oldest:
                        oldest = last_use
                        victim = fi
                frames[victim] = page
        history.append(frames.copy())

    return history, page_faults
