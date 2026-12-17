# If BY variable(s) have been specified, then the BY variable(s) should appear 
# in the output status data set in addition to the key variable, FIELDID, and STATUS.
import pytest
import banff.testing

import pandas as pd
from io import StringIO

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_donorH02(indataCharKey, expected_outstatus_01b, expected_outmatching_fields_01b):

    instat = pd.read_csv(StringIO("""
    ident area fieldid status
    REC01 A1 Q3 IPR
    REC04 A1 Q2 FTE
    REC04 A1 Q3 FTI
    REC04 A1 Q4 FTI
    """), sep=r'\s+', dtype={'ident': str, 'area': str, 'fieldid': str, 'status': str})
    
    indataCharKey['toexcl'] = indataCharKey['toexcl'].astype(str)
    for i, row in indataCharKey.iterrows():
        val = "."
        if indataCharKey.at[i,'total'] > 1000:
            val = "E"
        indataCharKey.at[i,'toexcl'] = val

    #Create Banff call
    donorimputation_h02= banff.testing.donorimp(
        indata=indataCharKey,
        instatus=instat,
        outdata=None,
        outstatus=None,#sasuser.outstat two-level name not possible here?
        outdonormap=None,
        edits="Q1 + Q2 + Q3 + Q4 = total;",
        post_edits="Q1 + Q2 + Q3 + Q4 - total <= 0;",
        min_donors=1,
        percent_donors=1,
        n=3,
        outmatching_fields=True,
        eligdon="any",
        unit_id="ident",
        must_match="STAFF",
        data_excl_var="toexcl",
        by="area",
        expected_outstatus=expected_outstatus_01b,
        expected_outmatching_fields=expected_outmatching_fields_01b,
        expected_warning_count=None,  # disable
    )