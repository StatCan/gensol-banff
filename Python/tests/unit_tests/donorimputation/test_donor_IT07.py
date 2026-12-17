from banff.testing import donorimp
import pytest

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_donor_IT07(JA_indata22, JA_instat19):
    """When a non-mandatory varlist is specified as an empty string, a specific message should address that situation
        """
    
    donorimp(
        # Banff Parameters
        indata=JA_indata22,
        instatus=JA_instat19,
        edits="Q1 + Q2 + Q3 + Q4 = total;",
        post_edits="Q1 + Q2 + Q3 + Q4 - total <= 0;",
        min_donors=1,
        percent_donors=1,
        n=3,
        outmatching_fields=True, 
        eligdon="any",
        unit_id="IDENT",
        must_match="",
        data_excl_var= "toexcl",
        #rand_num_var=""
        #,

        # Unit Test Parameters
        rc_should_be_zero=True,
        msg_list_contains_exact="NOTE: must_match specified without a variable list."
    )

