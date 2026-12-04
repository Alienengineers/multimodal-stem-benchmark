import pytest
from stembench.grading import grade_quantities, grade_response

def test_tolerance_pass():
    assert grade_quantities({"v":5}, {"v":5.005}, {"v":.01})["score"] == 100
def test_tolerance_fail():
    assert grade_quantities({"v":5}, {"v":5.2}, {"v":.01})["score"] == 0
def test_wrong_id():
    with pytest.raises(ValueError):
        grade_response({"task_id":"x","expected":{},"tolerances":{}}, {"task_id":"y"})
