@echo off

:: 启用全局延迟环境变量扩展
setlocal enabledelayedexpansion

:: 检查并请求管理员权限
NET SESSION >nul 2>&1
if %errorLevel% NEQ 0 (
    echo 请求管理员权限...
    powershell -Command "Start-Process '%~f0' -ArgumentList '%*' -Verb RunAs"
    exit /B
)

:: 设置工作目录为脚本所在目录
cd /d "%~dp0"

cls
echo ===================================================
echo      桌面宠物程序启动器 (完全可移植分享版本)
echo ===================================================
echo 功能介绍：
echo 1. 鼠标跟随：右键菜单可切换，双击宠物也可快速切换
echo 2. 物理掉落：宠物会受到重力影响自然掉落
echo 3. 状态切换：右键菜单中可选择多种宠物状态
echo 4. 情绪反馈：点击宠物会显示不同的情绪表达和消息
echo.
echo 此版本已优化为可直接分享，包含完整的环境检查和错误处理

rem 检查Python是否安装
echo 检查Python环境...

:: 尝试多种可能的Python命令
set PYTHON_CMD=
for %%p in (python python3 py) do (
    %%p --version >nul 2>&1
    if %errorlevel% EQU 0 (
        set PYTHON_CMD=%%p
        goto :PythonFound
    )
)

:PythonNotFound
    echo 错误：未找到Python。请先安装Python 3。
    echo 安装提示：
    echo 1. 请访问 https://www.python.org/downloads/
    echo 2. 下载并安装最新版本Python (推荐3.8-3.11)
    echo 3. 安装时务必勾选 "Add Python to PATH"
    echo 4. 安装完成后重启电脑
    echo.
    echo 也可以按任意键尝试自动下载并安装Python...
    pause >nul
    
    :: 尝试打开Python下载页面
    start https://www.python.org/downloads/
    echo 请在浏览器中下载并安装Python，然后重新运行此程序。
    pause
    exit /b 1

:PythonFound
    :: 检查Python版本
    for /f "tokens=2 delims=." %%v in ('%PYTHON_CMD% --version 2^>^&1') do set PYTHON_MAJOR=%%v
    
    echo 检测到Python版本: %PYTHON_CMD% (版本 %PYTHON_MAJOR%)
    
    :: 检查是否为Python 3
    if %PYTHON_MAJOR% LSS 3 (
        echo 错误：Python版本过低，请安装Python 3.8或更高版本。
        pause
        exit /b 1
    )
    
    echo Python环境检查通过。

rem 检查并创建必要的目录结构
echo 检查目录结构...

:: 创建所有必要的目录
for %%d in ("image" "data" "logs") do (
    if not exist "%%d" (
        echo 创建%%d文件夹...
        mkdir "%%d" || echo 警告：无法创建%%d文件夹，请检查权限
    )
)

:: 检查必要文件是否存在
set "MISSING_FILES="
for %%f in ("desktop_pet.py" "requirements.txt") do (
    if not exist "%%f" (
        set "MISSING_FILES=!MISSING_FILES! %%f"
    )
)

:: 如果有缺失文件，提示用户
if defined MISSING_FILES (
    echo 警告：缺少以下必要文件：!MISSING_FILES!
    echo 请确保所有文件都已正确下载或重新获取完整的程序包。
    echo.
    echo 继续启动可能会导致程序错误，是否继续？(Y/N)
    set /p "CONTINUE="
    if /i not "%CONTINUE%"=="Y" (
        exit /b 1
    )
)

echo 目录结构检查完成。

rem 安装依赖
echo 正在安装必要依赖...
echo （这可能需要一些时间，请耐心等待）

:: 启用延迟环境变量扩展，用于在循环中更新变量
setlocal enabledelayedexpansion

:: 如果requirements.txt不存在，自动创建
if not exist "requirements.txt" (
    echo 创建requirements.txt文件...
    echo PyQt5^>=5.15.0 > requirements.txt
    echo 已创建默认依赖列表
)

:: 升级pip
%PYTHON_CMD% -m pip install --upgrade pip

:: 定义多个备用源
set "PIP_SOURCES[0]=https://pypi.org/simple"               :: 官方源
set "PIP_SOURCES[1]=https://pypi.tuna.tsinghua.edu.cn/simple" :: 清华源
set "PIP_SOURCES[2]=https://mirrors.aliyun.com/pypi/simple"   :: 阿里云源
set "PIP_SOURCES[3]=https://pypi.mirrors.ustc.edu.cn/simple"  :: 中科大源

:: 尝试从多个源安装依赖
set "INSTALL_SUCCESS=0"
for /l %%i in (0,1,3) do (
    echo 尝试从源 !PIP_SOURCES[%%i]! 安装依赖...
    
    :: 安装依赖，添加超时参数
    %PYTHON_CMD% -m pip install --timeout 60 -r requirements.txt -i !PIP_SOURCES[%%i]!
    
    if !errorlevel! EQU 0 (
        set "INSTALL_SUCCESS=1"
        echo 依赖安装成功！
        goto :InstallSuccess
    ) else (
        echo 从源 !PIP_SOURCES[%%i]! 安装失败，尝试下一个源...
    )
)

:InstallSuccess
if !INSTALL_SUCCESS! EQU 0 (
    echo 错误：所有源都安装失败！
    echo.
    echo 请尝试以下解决方案：
    echo 1. 检查网络连接是否正常
    echo 2. 确保使用管理员权限运行此程序
    echo 3. 手动执行以下命令：
    echo    %PYTHON_CMD% -m pip install PyQt5 -i https://pypi.tuna.tsinghua.edu.cn/simple
    echo 4. 暂时关闭防火墙或杀毒软件后重试
    echo 5. 如果上述方法都不行，请手动下载依赖包并离线安装
    echo.
    echo 按任意键继续，将尝试跳过依赖安装直接启动...
    pause >nul
    echo 警告：跳过依赖安装可能导致程序无法正常运行！
)

echo 依赖安装完成或已跳过！

rem 运行桌面宠物
echo.  
echo ===================================================
echo                   宠物类型选择
echo ===================================================
echo 请选择要启动的宠物类型:
echo 1: 默认宠物 (推荐！包含全部功能：情绪反馈、物理掉落、鼠标跟随)
echo 2: 简单宠物 (基础功能，占用资源更少)
echo 3: 动画宠物 (更多动画效果)
echo 4: 增强宠物 (额外功能)
echo 5: 模板宠物 (供开发者参考)
echo.  
echo 使用提示:
echo - 点击宠物可查看情绪反馈
echo - 右键菜单可设置各种功能
echo - 双击宠物切换鼠标跟随
echo - 详细使用说明请查看 PETS_SHARE_GUIDE.md
set /p pet_type=请输入选择 (1-5，推荐选择1): 

:: 根据选择确定要运行的脚本
set "PET_SCRIPT="
if "%pet_type%"=="1" (
    echo 启动默认宠物 (包含全部功能)...
    echo 正在初始化宠物环境...
    set "PET_SCRIPT=desktop_pet.py"
) else if "%pet_type%"=="2" (
    echo 启动简单宠物...
    set "PET_SCRIPT=simple_pet.py"
) else if "%pet_type%"=="3" (
    echo 启动动画宠物...
    set "PET_SCRIPT=animated_pet.py"
) else if "%pet_type%"=="4" (
    echo 启动增强宠物...
    set "PET_SCRIPT=enhanced_pet.py"
) else if "%pet_type%"=="5" (
    echo 启动模板宠物...
    set "PET_SCRIPT=pet_template.py"
) else (
    echo 未识别的选择，启动默认宠物 (包含全部功能)...
    echo 正在初始化宠物环境...
    set "PET_SCRIPT=desktop_pet.py"
)

:: 检查脚本文件是否存在
if not exist "%PET_SCRIPT%" (
    echo 警告：找不到宠物脚本文件 %PET_SCRIPT%
    echo 尝试使用默认宠物脚本...
    set "PET_SCRIPT=desktop_pet.py"
    
    if not exist "%PET_SCRIPT%" (
        echo 错误：找不到默认宠物脚本！
        echo 请确保桌面宠物程序文件完整。
        pause
        exit /b 1
    )
)

:: 创建日志文件 - 处理时间格式中的空格
set "TIMESTAMP=%date:~0,4%%date:~5,2%%date:~8,2%_%time:~0,2%%time:~3,2%"
set "TIMESTAMP=%TIMESTAMP: =0%" :: 用0替换空格
set "LOG_FILE=logs/pet_start_%TIMESTAMP%.log"
echo 正在启动宠物程序，日志将保存到 %LOG_FILE%

:: 启动宠物程序，并记录输出到日志
%PYTHON_CMD% "%PET_SCRIPT%" > "%LOG_FILE%" 2>&1

:: 检查启动是否成功
if %errorlevel% NEQ 0 (
    echo 错误：宠物程序启动失败！
    echo 请查看日志文件获取详细错误信息：%LOG_FILE%
    echo.
    echo 常见解决方案：
    echo 1. 确认所有依赖已正确安装
    echo 2. 以管理员权限重新运行此程序
    echo 3. 检查是否有其他程序占用了相同资源
    echo 4. 尝试删除logs文件夹中的日志文件后重试
    echo.
    echo 按任意键查看错误日志...
    pause >nul
    
    :: 尝试打开日志文件
    if exist "%LOG_FILE%" (
        notepad "%LOG_FILE%"
    )
)

rem 程序运行结束
echo.
echo ===================================================
echo                   程序执行完成
===================================================
if %errorlevel% EQU 0 (
    echo 桌面宠物程序已成功启动！
    echo 您可以开始与宠物互动了！
) else (
    echo 程序执行过程中遇到了一些问题。
    echo 请参考上述错误信息或日志文件进行排查。
)
echo.
echo 提示：
echo - 详细使用说明请查看 PETS_SHARE_GUIDE.md 文件
echo - 如有问题，请确保以管理员权限运行此程序
echo - 分享时请将整个文件夹一起发送给朋友
echo.
echo 按任意键退出...
pause >nul

:: 结束局部环境变量设置，避免环境变量污染
endlocal