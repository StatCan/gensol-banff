"""Basic test checks duplicate file output validation

If the same file path is specified for multiple output datasets in a single call,
an exception should occur.  

Tests derived from user guide example 1.
"""
import pandas as pd
import pytest

import banff.testing as banfftest
from banff import outlier
from banff._common.src.exceptions import ProcedureInputError


@pytest.mark.m_auto_pass
def test_donorimp_duplicate_indata_cols():
    """Run outlier using an indata dataframe containing duplicate column names"""

    expected_error_msg = (r"Dataset indata may not contain duplicate column names, regardless of case: "
                          r"\{'IDENT': \['IDENT', 'ident'\], 'X01': \['X01', 'x01'\], 'PROV': \['Prov', 'pRoV'\]\}")

    with pytest.raises(ProcedureInputError, match=expected_error_msg):
        outlier(
            indata=pd.DataFrame(columns= ["IDENT", "X01", "X02", "Prov", "ident", "pRoV", "x01"]),
            method="HB",
            mii=4,
            mei=2.5,
            mdm=0.05,
            outlier_stats=True,
            accept_negative=True,
            unit_id="ident",
            var="X01 X02",
            by="Prov",
        )

@pytest.mark.m_auto_pass
def test_donorimp_duplicate_indata_hist_cols():
    """Run outlier using an indata_hist dataframe containing duplicate column names"""

    expected_error_msg = (r"Dataset indata_hist may not contain duplicate column names, regardless of case: "
                          r"\{'IDENT': \['IDENT', 'ident'\], 'X01': \['X01', 'x01'\], 'PROV': \['Prov', 'pRoV'\]\}")

    with pytest.raises(ProcedureInputError, match=expected_error_msg):
        outlier(
            indata=pd.DataFrame(columns= ["IDENT", "X01", "X02", "Prov"]),
            indata_hist=pd.DataFrame(columns= ["IDENT", "X01", "X02", "Prov", "ident", "pRoV", "x01"]),
            method="HB",
            mii=4,
            mei=2.5,
            mdm=0.05,
            outlier_stats=True,
            accept_negative=True,
            unit_id="ident",
            var="X01 X02",
            by="Prov",
        )

# invoke pytest if this file is executed directly
if __name__ == "__main__":
    banfftest.run_pytest()
