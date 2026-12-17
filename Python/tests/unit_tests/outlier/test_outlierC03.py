import pytest
import banff.testing

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
@pytest.mark.m_precision # SAS&Python dataset only equal when rounded to 9 decimal places
def test_outlierC03_a(outlier_indata_01, outlier_inhist_01, outlier_expected_outstatus_c03, outlier_expected_outstatus_detailed_c03):
    #### arrange
    indata=outlier_indata_01
    indata_hist = outlier_inhist_01
    expected_outstatus = outlier_expected_outstatus_c03
    #### act
    #Create Banff call
    banff_call= banff.testing.outlier(
        indata=indata,
        indata_hist=indata_hist,
        method="HB",
        mii=3,
        mei=2,
        outlier_stats=True,
        unit_id="ident",
        var="V1 V2",
        with_var="V1 V2",
        trace=True,
        expected_outstatus=expected_outstatus,
        expected_outstatus_detailed=outlier_expected_outstatus_detailed_c03,
        round_data=9,
    )

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
@pytest.mark.m_precision # SAS&Python dataset only equal when rounded to 9 decimal places
def test_outlierC03_b(outlier_indata_01, outlier_inhist_01, outlier_expected_outstatus_c03, outlier_expected_outstatus_detailed_c03_b):
    #### arrange
    indata=outlier_indata_01
    indata_hist = outlier_inhist_01
    expected_outstatus = outlier_expected_outstatus_c03

    #### act
    #Create Banff call
    banff_call= banff.testing.outlier(
        indata=indata,
        #indata_hist=indata_hist,
        method="HB",
        mii=3,
        mei=2,
        outlier_stats=True,
        unit_id="ident",
        var="V1 V2",
        with_var="V2 V1",
        expected_outstatus=expected_outstatus,
        expected_outstatus_detailed=outlier_expected_outstatus_detailed_c03_b,
        round_data=9,
    )


@pytest.mark.m_validated
@pytest.mark.m_auto_pass
@pytest.mark.m_precision # SAS&Python dataset only equal when rounded to 9 decimal places
def test_outlierC03_c(outlier_indata_01, outlier_inhist_01, outlier_expected_outstatus_c03_c, outlier_expected_outstatus_detailed_c03_c):
    #### arrange
    indata=outlier_indata_01
    indata_hist = outlier_inhist_01
    expected_outstatus = outlier_expected_outstatus_c03_c
    
    #### act
    #Create Banff call
    banff_call= banff.testing.outlier(
        indata=indata,
        indata_hist=indata_hist,
        method="sg",
        beta_i=1.5,
        beta_e=0.5,
        outlier_stats=True,
        unit_id="ident",
        var="V1 V2",
        with_var="V1 V2",
        expected_outstatus=expected_outstatus,
        expected_outstatus_detailed=outlier_expected_outstatus_detailed_c03_c,
        round_data=9,
    )
