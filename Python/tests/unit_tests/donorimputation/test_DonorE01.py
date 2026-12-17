# The input data set need not be sorted in ascending order by the key variable. 
# To verify that unsorted (by key variable) data sets are accepted.
import pytest
import banff.testing

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
def test_donorE01(indataCharKey, instatCharKey, expected_outdata_03, expected_outdonormap_05):
    #### arrange
    indataCharKey['toexcl'] = indataCharKey['toexcl'].astype(str)
    indataCharKey.at[1,'ident'] = "REC04"
    indataCharKey.at[2,'ident'] = "REC02"
    indataCharKey.at[0,'area'] = "A2"

    for i, row in indataCharKey.iterrows():
        val = "."
        if indataCharKey.at[i,'total'] > 1000:
            val = "E"
        indataCharKey.at[i,'toexcl'] = val

    #Create Banff call
    donorimputation_e01= banff.testing.donorimp(
        indata=indataCharKey,
        instatus=instatCharKey,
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
        unit_id="ident",
        must_match="STAFF",
        data_excl_var="toexcl",
        expected_outdata=expected_outdata_03,
        expected_outdonormap=expected_outdonormap_05,
    )
