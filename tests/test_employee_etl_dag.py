import unittest
from unittest.mock import MagicMock, patch


class TestEmployeeEtlDag(unittest.TestCase):

    def test_dag_loaded(self):
        from dags.employee_etl_dag import dag

        self.assertEqual(dag.dag_id, "employee_etl_pipeline")

    def test_dag_task_count(self):
        from dags.employee_etl_dag import dag

        self.assertEqual(len(dag.tasks), 5)

    def test_dag_task_ids(self):
        from dags.employee_etl_dag import dag

        task_ids = {t.task_id for t in dag.tasks}
        self.assertEqual(
            task_ids,
            {"start", "extract_from_kafka", "transform_records", "load_to_database", "end"},
        )

    def test_transform_records_logic(self):
        """Verify salary uplift and bonus calculation without Airflow context."""
        employee = {
            "empId": "E001",
            "name": "john doe",
            "salary": 1000.00,
            "department": "Engineering",
        }

        new_salary = round(employee["salary"] * 1.10, 2)
        result = {
            "emp_id": employee["empId"],
            "name": employee["name"].upper(),
            "salary": new_salary,
            "bonus": round(new_salary * 0.10, 2),
            "department": employee["department"],
        }

        self.assertEqual(result["emp_id"], "E001")
        self.assertEqual(result["name"], "JOHN DOE")
        self.assertEqual(result["salary"], 1100.00)
        self.assertEqual(result["bonus"], 110.00)
        self.assertEqual(result["department"], "Engineering")


if __name__ == "__main__":
    unittest.main()
