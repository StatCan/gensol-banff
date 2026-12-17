from banff.testing import donorimp
import pytest

#@pytest.mark.m_in_development
@pytest.mark.m_incomplete
#required to complete test case
#   - compare outdonormap with control dataset
@pytest.mark.m_validated
@pytest.mark.m_auto_pass # complete enough to be valuable at this point
def test_donorT13(JA_indata27, JA_instat28):

    donorimp(
        # Banff Parameters
        indata=JA_indata27,
        instatus=JA_instat28,
        edits="Q1 + Q2 + Q3 + Q4 = total;",
        post_edits="Q1 + Q2 + Q3 + Q4 - total <= 0;",
        min_donors=1,
        percent_donors=1,
        n=5,
        outmatching_fields=True, 
        eligdon="o",
        unit_id="IDENT",
        must_match="STAFF",
        data_excl_var= "TOEXCL"
        ,

        # Unit Test Parameters
        rc_should_be_zero=True
    )