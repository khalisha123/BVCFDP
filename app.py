import streamlit as st


def grade_from_percentage(pct: float) -> str:
	if pct >= 90:
		return "A+"
	if pct >= 80:
		return "A"
	if pct >= 70:
		return "B"
	if pct >= 60:
		return "C"
	if pct >= 50:
		return "D"
	return "F"


def main() -> None:
	st.set_page_config(page_title="Marks Calculator", layout="centered")
	st.title("Student Marks Calculator")

	st.markdown("Enter the number of subjects, then enter marks (0-100) for each subject.")

	cols = st.columns([1, 1, 0.6])
	with cols[0]:
		num_subjects = st.number_input("Number of subjects", min_value=1, max_value=50, value=3, step=1)
	with cols[1]:
		default_max = 100
		max_marks = st.number_input("Max marks per subject", min_value=1, max_value=1000, value=100, step=1)
	with cols[2]:
		set_btn = st.button("Set")

	# create dynamic inputs
	marks = []
	st.markdown("---")

	if 'marks_state' not in st.session_state or set_btn:
		# initialize session state marks
		st.session_state.marks_state = [0.0] * int(num_subjects)

	# Ensure session_state array length matches num_subjects
	if len(st.session_state.marks_state) != int(num_subjects):
		st.session_state.marks_state = st.session_state.marks_state[:int(num_subjects)] + [0.0] * (int(num_subjects) - len(st.session_state.marks_state))

	for i in range(int(num_subjects)):
		key = f"mark_{i}"
		st.session_state.marks_state[i] = st.number_input(f"Subject {i+1} marks", min_value=0.0, max_value=float(max_marks), value=float(st.session_state.marks_state[i]), step=1.0, key=key)

	col_calc, col_reset = st.columns(2)
	with col_calc:
		if st.button("Calculate"):
			# validate marks
			if any(m < 0 or m > max_marks for m in st.session_state.marks_state):
				st.error(f"Please enter marks between 0 and {max_marks} for all subjects.")
			else:
				total = sum(st.session_state.marks_state)
				max_total = int(num_subjects) * int(max_marks)
				percentage = (total / max_total) * 100 if max_total > 0 else 0.0
				grade = grade_from_percentage(percentage)
				st.success("Result computed")
				st.metric("Total", f"{total:.2f} / {max_total}")
				st.metric("Percentage", f"{percentage:.2f}%")
				st.info(f"Grade: {grade}")

	with col_reset:
		if st.button("Reset"):
			st.session_state.marks_state = [0.0] * int(num_subjects)
			st.experimental_rerun()


if __name__ == "__main__":
	main()
