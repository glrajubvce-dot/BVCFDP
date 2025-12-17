"""Student Percentage & Grade Calculator Streamlit App

This app asks for the number of subjects, collects marks for each subject,
and then computes the total, percentage and grade for the student.
"""

import streamlit as st
from typing import List


def get_grade(percentage: float) -> str:
	"""Return grade corresponding to percentage."""
	if percentage >= 90:
		return "A+"
	if percentage >= 80:
		return "A"
	if percentage >= 70:
		return "B"
	if percentage >= 60:
		return "C"
	if percentage >= 50:
		return "D"
	return "F"


def main():
	st.set_page_config(page_title="Percentage & Grade Calculator", layout="centered")
	st.title("📊 Student Percentage & Grade Calculator")

	st.write("Enter the number of subjects, then fill marks for each subject (0-100).")

	num_subjects = st.number_input("Number of subjects", min_value=1, max_value=20, value=3, step=1, key="num_subj")

	with st.form("marks_form"):
		marks: List[int] = []
		for i in range(int(num_subjects)):
			marks.append(
				st.number_input(f"Marks for subject {i+1}", min_value=0, max_value=100, step=1, key=f"mark_{i}")
			)

		submitted = st.form_submit_button("Calculate")

	if submitted:
		if any(m is None for m in marks):
			st.warning("Please enter marks for all subjects.")
			return

		total = sum(marks)
		max_total = int(num_subjects) * 100
		percentage = (total / max_total) * 100
		grade = get_grade(percentage)

		st.success("Results")
		st.write(f"**Total Marks:** {total} / {max_total}")
		st.metric(label="Percentage", value=f"{percentage:.2f}%")
		st.write(f"**Grade:** {grade}")

		# Show a simple breakdown table
		rows = [{"Subject": i + 1, "Marks": marks[i]} for i in range(len(marks))]
		st.table(rows)


if __name__ == "__main__":
	main()

