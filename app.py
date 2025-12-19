import streamlit as st
import pandas as pd

from fifo import fifo_page_replacement
from opt import opt_page_replacement
from lru import lru_page_replacement
from second_chance import second_chance_page_replacement
from nru import nru_page_replacement


st.title("Page Replacement Algorithm Simulator(FIFO,LRU,OPT,Second_Chance,NRU)")

ref_input = st.text_input(
    "Reference String（空白分隔）",
    "A B C A B D A B C D"
)
reference = ref_input.split()

frames = st.slider("Frame 數量", 2,20, 3)

algo = st.selectbox(
    "選擇演算法",
    ["FIFO", "OPT", "LRU","Second Chance", "NRU"]
)

if st.button("Run Simulation"):

    # ===== 單一演算法結果 =====
    if algo == "FIFO":
        history, faults = fifo_page_replacement(reference, frames)
    elif algo == "OPT":
        history, faults = opt_page_replacement(reference, frames)
    elif algo == "lru":
        history, faults = lru_page_replacement(reference, frames)

    elif algo == "Second Chance":
        history, faults = second_chance_page_replacement(reference, frames)
    
    else:
        history, faults = nru_page_replacement(reference, frames)


    st.subheader("結果")
    st.write(f"Page Faults：**{faults}**")
    st.write(f"Fault Rate：**{faults / len(reference):.2f}**")



    # ===== 折線圖比較 =====
    st.subheader("Page Fault vs Frame 數量")

    frame_range = range(2, 8)
    fifo_pf, opt_pf, lru_pf,sc_pf, nru_pf = [] ,[], [], [], []

    for f in frame_range:
        _, pf_fifo = fifo_page_replacement(reference, f)
        _, pf_opt = opt_page_replacement(reference, f)
        _, pf_lru = lru_page_replacement(reference, f)
        _, pf_sc = second_chance_page_replacement(reference, f)
        _, pf_nru = nru_page_replacement(reference, f)


        fifo_pf.append(pf_fifo)
        opt_pf.append(pf_opt)
        lru_pf.append(pf_lru)
        sc_pf.append(pf_sc)
        nru_pf.append(pf_nru)

    chart_df = pd.DataFrame({
        "Frames": list(frame_range),
        "FIFO": fifo_pf,
        "OPT": opt_pf,
        "LRU": lru_pf,
        "Second Chance": sc_pf,
        "NRU": nru_pf
    })

    st.line_chart(chart_df.set_index("Frames"))
