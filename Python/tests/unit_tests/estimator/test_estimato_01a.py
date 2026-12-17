import pytest
from banff.testing import estimato

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_estimato01a01(estimato_indata_01a, estimato_instatus_01a, estimato_inestimator_01a):
    #### arrange
    # set countcriteria to non-missing value when missing value expected
    estimato_inestimator_01a.at[0,'countcriteria']=1

    #### act
    estimato(
        # Banff parameters
        indata=estimato_indata_01a,
        instatus=estimato_instatus_01a,
        inestimator=estimato_inestimator_01a,
        unit_id="ID",
        seed=30000
        ,

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains_exact="ERROR: Estimator: Estimator 0: COUNTCRITERIA cannot be specified for an EF estimator that does not calculate an average."
    )



@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_estimato01a02(estimato_indata_01a, estimato_instatus_01a, estimato_inestimator_01a):
    #### arrange
    # set percent criteria to invalid value
    estimato_inestimator_01a.at[0,'percentcriteria']=10

    #### act
    estimato(
        # Banff parameters
        indata=estimato_indata_01a,
        instatus=estimato_instatus_01a,
        inestimator=estimato_inestimator_01a,
        unit_id="ID",
        seed=30000
        ,

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="ERROR: Estimator: Estimator 0: PERCENTCRITERIA cannot be specified for an EF estimator that does not calculate an average."
    )


@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_estimato01a03(estimato_indata_01a, estimato_instatus_01a, estimato_inestimator_01a):
    #### arrange
    # specify excludeimputed when we shouldn't
    estimato_inestimator_01a.at[0,'excludeimputed']="Y"

    #### act
    estimato(
        # Banff parameters
        indata=estimato_indata_01a,
        instatus=estimato_instatus_01a,
        inestimator=estimato_inestimator_01a,
        unit_id="ID",
        seed=30000
        ,

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="ERROR: Estimator: Estimator 0: EXCLUDEIMPUTED cannot be specified for an EF estimator that does not calculate an average or does not have a random error to calculate."
    )


@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_estimato01a04(estimato_indata_01a, estimato_instatus_01a, estimato_inestimator_01a):
    #### arrange
    # specify excludeoutliers when we shouldn't
    estimato_inestimator_01a.at[0,'excludeoutliers']="Y"

    #### act
    estimato(
        # Banff parameters
        indata=estimato_indata_01a,
        instatus=estimato_instatus_01a,
        inestimator=estimato_inestimator_01a,
        unit_id="ID",
        seed=30000
        ,

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="ERROR: Estimator: Estimator 0: EXCLUDEOUTLIERS cannot be specified for an EF estimator that does not calculate an average or does not have a random error to calculate."
    )


@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_estimato01a05(estimato_indata_01a, estimato_instatus_01a, estimato_inestimator_01a):
    #### arrange
    # make some things invalid
    estimato_inestimator_01a.at[0,'excludeimputed']="N"
    estimato_inestimator_01a.at[0,'excludeoutliers']="N"
    estimato_inestimator_01a.at[0,'countcriteria']=5
    estimato_inestimator_01a.at[0,'percentcriteria']=10
    estimato_inestimator_01a.at[0,'weightvariable']="W"

    #### act
    estimato(
        # Banff parameters
        indata=estimato_indata_01a,
        instatus=estimato_instatus_01a,
        inestimator=estimato_inestimator_01a,
        unit_id="ID",
        seed=30000
        ,

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=5,
        msg_list_contains=[
            "ERROR: Estimator: Estimator 0: EXCLUDEIMPUTED cannot be specified for an EF estimator that does not calculate an average or does not have a random error to calculate.",
            "ERROR: Estimator: Estimator 0: EXCLUDEOUTLIERS cannot be specified for an EF estimator that does not calculate an average or does not have a random error to calculate.",
            "ERROR: Estimator: Estimator 0: COUNTCRITERIA cannot be specified for an EF estimator that does not calculate an average.",
            "ERROR: Estimator: Estimator 0: PERCENTCRITERIA cannot be specified for an EF estimator that does not calculate an average.",
            "ERROR: Estimator: Estimator 0: WEIGHTVARIABLE cannot be specified for an EF estimator that does not calculate an average."
        ]
    )