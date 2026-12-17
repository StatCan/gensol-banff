## Purpose: Test case should run without error and sumulates user giving 
##              - only MISSING values for numeric variable
##              - some blank '' values for character variables
## Comment: This is based on ErrorK02
## Date written: 2023-April-28
## Written by: Stephen Arsenault
import pytest
import os
import banff.testing

@pytest.mark.m_validated
@pytest.mark.m_auto_pass
@pytest.mark.m_bug # numeric variable with all missing values causes fatal error for Banff <= 3.01.001a2.dev3
@pytest.mark.m_jira_69
def test_error_IT01(errorloc_indata_IT01):
    #### arrange
    indata=errorloc_indata_IT01
    indata[['IDENT']]=indata[['IDENT']].fillna('')
    
    #### act
    #Create Banff call
    errorloc_call= banff.testing.errorloc(
        indata=indata,
        outstatus=None,
        outreject=None,
        edits="x1>=5; x1<=10; x2>=-1; x1+x2<=50; x3>=100; x3<=150; x1+x2+x3>=135; x1+x2+x3<=210;",
        accept_negative=False,
        seed=1,
        unit_id="IDENT",
        msg_list_contains="Number of observations dropped because the key is missing ..:       2      33.33%",
    )