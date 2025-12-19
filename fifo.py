def fifo_page_replacement(reference, frames_count):
    frames = []
    history = []
    page_faults = 0
    queue_index = 0

    for page in reference:
        if page not in frames:
            page_faults += 1
            if len(frames) < frames_count:
                frames.append(page)
            else:
                frames[queue_index] = page
                queue_index = (queue_index + 1) % frames_count
        history.append(frames.copy())

    return history, page_faults
