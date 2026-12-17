@echo off
echo Jansson build script for windows

@REM setup build tools
call ..\..\build\windows\setup_build_tools.cmd
if errorlevel 1 exit /b %errorlevel%

echo.
md builds\x64
pushd builds\x64
echo created and entered build directory: %CD%

echo. 
echo generate solution
@REM use VS 2019
cmake -A x64 ..\..\..\_submodules\jansson
if errorlevel 1 exit /b %errorlevel%

echo.
echo build solution
set "SOLUTION=jansson.sln"
if not exist "%SOLUTION%" set "SOLUTION=%SOLUTION%x"
msbuild -m -t:build -p:configuration=Release %SOLUTION%
if errorlevel 1 exit /b %errorlevel%

popd