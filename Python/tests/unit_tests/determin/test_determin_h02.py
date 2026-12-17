import pytest
from banff.testing import determin

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_determin_h02(determin_indata_05, determin_instatus_02, determin_outdata_01, determin_outstatus_02):
    #### arrange
    determin_indata_05.loc[0, 'TOT1'] = 176.7
    determin_instatus_02.loc[4, 'STATUS'] = 'FTI'

    determin_outdata_01.loc[0, 'VB'] = 149.05
    determin_outdata_01.loc[0, 'TOT1'] = 211.8

    #### act
    determin(
        # Outlier Parameters
        indata=determin_indata_05,
        instatus=determin_instatus_02,
        edits="""VA >= 0.001; VC >= 0.0001; VE >= 0.0001; 
                    VA + VB + VC + VD = TOT1; VE + VF + VG = TOT2; TOT1 + TOT2 = GT;""",
        accept_negative=True,
        unit_id="REC",
        trace=True,

        # Unit Test Parameters
        expected_warning_count=1,
        rc_should_be_zero=True,
        #round_data=13, # floating point precision issue here
        expected_outdata=determin_outdata_01,
        expected_outstatus=determin_outstatus_02
    )
