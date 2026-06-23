import streamlit as st
from typing import Any, Dict, List

Task = Dict[str, Any]


def init_state() -> None:
    if "tasks" not in st.session_state:
        st.session_state.tasks = []  # type: List[Task]


def add_task(task_text: str) -> None:
    trimmed_text = task_text.strip()
    if trimmed_text:
        st.session_state.tasks.append({"text": trimmed_text, "done": False})


def remove_task(index: int) -> None:
    st.session_state.tasks.pop(index)


def toggle_task(index: int) -> None:
    st.session_state.tasks[index]["done"] = not st.session_state.tasks[index]["done"]


def get_summary(tasks: List[Task]) -> Dict[str, int]:
    total = len(tasks)
    done = sum(1 for task in tasks if task["done"])
    undone = total - done
    return {"total": total, "done": done, "undone": undone}


def main() -> None:
    st.set_page_config(page_title="할 일 관리", page_icon="✅", layout="centered")
    init_state()

    st.title("할 일(To-Do) 관리 앱")
    st.write("할 일을 추가하고, 완료 표시를 하고, 삭제할 수 있습니다.")

    with st.form(key="task_form"):
        task_text = st.text_input("새 할 일", placeholder="예: 장보기 목록 작성")
        submit = st.form_submit_button("추가")
        if submit:
            add_task(task_text)

    summary = get_summary(st.session_state.tasks)
    st.metric(label="전체", value=summary["total"])
    st.metric(label="완료", value=summary["done"])
    st.metric(label="미완료", value=summary["undone"])

    st.markdown("---")
    if not st.session_state.tasks:
        st.info("현재 등록된 할 일이 없습니다. 새 할 일을 추가해주세요.")
        return

    for index, task in enumerate(st.session_state.tasks):
        cols = st.columns([0.1, 0.7, 0.2])
        with cols[0]:
            checked = st.checkbox("", value=task["done"], key=f"task_{index}_done")
            if checked != task["done"]:
                toggle_task(index)
        with cols[1]:
            style = "text-decoration: line-through; color: gray;" if task["done"] else ""
            st.markdown(f"<span style=\"{style}\">{task['text']}</span>", unsafe_allow_html=True)
        with cols[2]:
            if st.button("삭제", key=f"task_{index}_delete"):
                remove_task(index)
                st.experimental_rerun()


if __name__ == "__main__":
    main()
