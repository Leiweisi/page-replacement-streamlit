import random

def nru_page_replacement(reference, frames_count):
    frames = []
    ref_bits = []     # R bit（0 / 1）
    history = []
    page_faults = 0

    for page in reference:
        if page in frames:
            idx = frames.index(page)
            ref_bits[idx] = 1
        else:
            page_faults += 1

            if len(frames) < frames_count:
                frames.append(page)
                ref_bits.append(1)
            else:
                # 找 R=0 的頁面
                candidates = [i for i, r in enumerate(ref_bits) if r == 0]

                if candidates:
                    victim = random.choice(candidates)
                else:
                    # 全部都是 R=1 → 隨機選一個
                    victim = random.randrange(frames_count)

                frames[victim] = page
                ref_bits[victim] = 1

        # 模擬 OS 週期性清除 R bit（簡化）
        ref_bits = [0 if random.random() < 0.3 else r for r in ref_bits]

        history.append(frames.copy())

    return history, page_faults
