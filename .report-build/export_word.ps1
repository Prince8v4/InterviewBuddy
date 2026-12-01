$ErrorActionPreference = 'Stop'
$inputPath = (Resolve-Path -LiteralPath 'InterviewBuddy_Project_Report_60_Plus_Pages.docx').Path
$outputPath = Join-Path (Resolve-Path -LiteralPath '.report-build').Path 'InterviewBuddy_Project_Report.pdf'
$wordApp = New-Object -ComObject Word.Application
$wordApp.Visible = $false
$wordApp.DisplayAlerts = 0
$document = $null
try {
    $document = $wordApp.Documents.Open($inputPath, $false, $true)
    $document.Repaginate()
    Write-Output ('WORD_PAGES=' + $document.ComputeStatistics(2))
    $document.ExportAsFixedFormat($outputPath, 17)
    Write-Output ('PDF=' + $outputPath)
}
finally {
    if ($document) { $document.Close($false) }
    $wordApp.Quit()
    [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($wordApp)
}
