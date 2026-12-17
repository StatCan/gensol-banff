from banff.testing import donorimp
import pytest

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_donorU03_b(JA_indata32, JA_instat33):
    donorimp(
        # Banff Parameters
        indata=JA_indata32,
        instatus=JA_instat33,
        edits="VAR1>=0; VAR2>=0; VAR1<=VAR2;",
        min_donors=1,
        percent_donors=1,
        n=25,
        n_limit=1,
        mrl=-.5,
        seed=100,
        unit_id="IDENT",
        must_match="VAR2",
        by="AREA"
        ,

        # Unit Test Parameters
        rc_should_be_zero=False,
        expected_error_count=1,
        msg_list_contains="ERROR: Invalid mrl. mrl must be greater than 0."
    )

