@echo off
echo Arrow build script for windows

@REM setup build tools
call ..\..\build\windows\setup_build_tools.cmd
if errorlevel 1 exit /b %errorlevel%

echo.
md build
pushd build
echo created and entered build directory: %CD%

echo. 
echo generate solution
cmake ..\..\_submodules\arrow-nanoarrow
if errorlevel 1 exit /b %errorlevel%

echo.
echo build solution
set "SOLUTION=nanoarrow.sln"
if not exist "%SOLUTION%" set "SOLUTION=%SOLUTION%x"
msbuild -m -t:build -p:configuration=Release %SOLUTION%
if errorlevel 1 exit /b %errorlevel%

popd