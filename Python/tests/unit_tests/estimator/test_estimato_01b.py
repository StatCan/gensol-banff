import pytest
import banff.testing

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_estimato01b01(estimato_indata_01a, estimato_instatus_01a, estimato_inestimator_01b, estimato_outdata_01b, estimato_outstatus_01b):
    #### arrange
    indata=estimato_indata_01a
    instatus = estimato_instatus_01a
    inestimator = estimato_inestimator_01b

    indata.at[2, 'Z'] = None # set value to missing
    instatus.drop([0,1], inplace=True) # drop first 2 rows
    
    #### act
    #Create Banff call
    banff_call= banff.testing.estimato(
        indata=indata,
        instatus=instatus,
        inestimator=inestimator,
        unit_id="ID",
        seed=30000,
        capture=True,
        msg_list_contains="""
        Estimator 0.
        Count = 2 Percent = 66.67 not weighted.
        Average    Period              Variable
        1.50000    CURR                Z""",
        expected_outdata=estimato_outdata_01b,
        expected_outstatus=estimato_outstatus_01b,
        expected_warning_count=None,  # disabled warning check

    )