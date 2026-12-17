import pytest
import banff.testing

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_estimato04a01(estimato_indata_04a, estimato_instatus_04a, estimato_inestimator_04a, estimato_inalgorithm_04a,
                       estimato_outacceptable_04a, estimato_outest_ef_04a, estimato_outest_parm_04a):
    #### arrange
    indata=estimato_indata_04a
    instatus = estimato_instatus_04a
    inestimator = estimato_inestimator_04a
    inalgorithm = estimato_inalgorithm_04a
    
    #### act
    #Create Banff call
    banff_call= banff.testing.estimato(
        indata=indata,
        instatus=instatus,
        inestimator=inestimator,
        inalgorithm=inalgorithm,
        unit_id="ID",
        seed=30000,
        msg_list_contains="""
    Statistics on imputation:
    ------------------------
    Est Variable                            FTI    Imp    */0    Neg
    0   Z                                     0      0      0      0
    1   Y                                     0      0      0      0
    2   W                                     0      0      0      0""",
        expected_outacceptable=estimato_outacceptable_04a,
        expected_outest_ef=estimato_outest_ef_04a,
        expected_outest_parm=estimato_outest_parm_04a,
        expected_warning_count=None,  # disable
    )