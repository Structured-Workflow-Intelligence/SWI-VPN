$ErrorActionPreference = "Stop"
Write-Host "SWI component rebuild inspection"

if (Test-Path "package.json") {
    if (!(Test-Path "package-lock.json")) {
        throw "package.json exists but package-lock.json is missing. Generate and review the lock first."
    }
    npm ci --ignore-scripts
    if ($LASTEXITCODE -ne 0) { throw "npm ci failed" }

    $Package = Get-Content package.json -Raw | ConvertFrom-Json
    if ($Package.scripts.test) {
        npm test -- --run
        if ($LASTEXITCODE -ne 0) { throw "npm test failed" }
    }
    if ($Package.scripts.build) {
        npm run build
        if ($LASTEXITCODE -ne 0) { throw "npm build failed" }
    }
}

if ((Test-Path "gradlew.bat") -and (Test-Path "settings.gradle.kts" -or Test-Path "settings.gradle")) {
    .\gradlew.bat --no-daemon test
    if ($LASTEXITCODE -ne 0) { throw "Gradle tests failed" }
}

if (Test-Path "pyproject.toml") {
    if (Get-Command uv -ErrorAction SilentlyContinue) {
        uv lock --check
        if ($LASTEXITCODE -ne 0) { throw "uv lock check failed" }
    }
    python -m compileall -q .
    if ($LASTEXITCODE -ne 0) { throw "Python compile check failed" }
}

Write-Host "Rebuild checks completed. Review the output and reports."
