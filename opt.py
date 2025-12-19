def opt_page_replacement(reference, frames_count):
    frames = []
    history = []
    page_faults = 0
    n = len(reference)

    for i, page in enumerate(reference):
        if page not in frames:
            page_faults += 1
            if len(frames) < frames_count:
                frames.append(page)
            else:
                farthest = -1
                victim = 0
                for fi, fpage in enumerate(frames):
                    try:
                        next_use = reference.index(fpage, i+1)
                    except ValueError:
                        victim = fi
                        break
                    if next_use > farthest:
                        farthest = next_use
                        victim = fi
                frames[victim] = page
        history.append(frames.copy())

    return history, page_faults
