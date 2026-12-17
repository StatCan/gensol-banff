#############################################################################################################
## Description: Conversion of SAS test case to Python: donorR01
## Command to run in CMD: python -m pytest test_donorR01.py
## Notes:
## Last Updated: 2023-apr-20
#############################################################################################################
import pytest
import banff.testing

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_donorR01(JA_indata7, instatCharKey):
    #### arrange
    #synthetic input dataset - indata
    indata = JA_indata7
    
    #synthetic input dataset - instatus
    instat = instatCharKey

    #### act
    #create Banff call
    donorimp_R01 = banff.testing.donorimp(
        indata=indata,
        instatus=instat,
        outdata=None,
        outstatus=None,
        outdonormap=None,
        edits="Q1 + Q2 + Q3 + Q4 = total;",
        post_edits="Q1 + Q2 + Q3 + Q4 - total <= 0;",
        min_donors=1,
        percent_donors=1,
        n=3,
        outmatching_fields=True, 
        eligdon="any",
        unit_id="IDENT",
        must_match="STAFF",
        data_excl_var= "toexcl",
        msg_list_contains="value chosen by the system"
    )