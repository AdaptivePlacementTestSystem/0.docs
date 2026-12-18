# Cập nhật mục lục/danh mục bằng Word, lưu lại .docx, xuất PDF và báo số trang.
param([string]$Docx = "$PSScriptRoot\..\build\Nhom06_BaoCao_TLCN_CAT-Rasch.docx")
$Docx = (Resolve-Path $Docx).Path
$Pdf = [System.IO.Path]::ChangeExtension($Docx, '.pdf')
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {
    $doc = $word.Documents.Open($Docx, $false, $false)
    $doc.Fields.Update() | Out-Null
    foreach ($t in $doc.TablesOfContents) { $t.Update() | Out-Null }
    foreach ($f in $doc.TablesOfFigures) { $f.Update() | Out-Null }
    # Đồng bộ định dạng dòng trong Mục lục & Danh mục hình/bảng (built-in wdStyleTOC1=-20, wdStyleTOC2=-21, wdStyleTOC3=-22, wdStyleTableOfFigures=-36)
    foreach ($sid in @(-20, -21, -22, -36)) {
        try {
            $st = $doc.Styles.Item($sid)
            $st.Font.Name = 'Times New Roman'
            $st.Font.Size = 12.5
            $st.ParagraphFormat.LineSpacingRule = 5
            $st.ParagraphFormat.LineSpacing = 14.2
            $st.ParagraphFormat.SpaceBefore = 0
            $st.ParagraphFormat.SpaceAfter = 1.5
        } catch {}
    }
    $doc.Repaginate() | Out-Null
    foreach ($t in $doc.TablesOfContents) { $t.UpdatePageNumbers() | Out-Null }
    foreach ($f in $doc.TablesOfFigures) { $f.UpdatePageNumbers() | Out-Null }
    # bỏ cờ updateFields để Word không hỏi lại khi mở
    $doc.Save()
    $doc.ExportAsFixedFormat($Pdf, 17)
    $pages = $doc.ComputeStatistics(2)
    # trang bắt đầu Chương 1 và TÀI LIỆU THAM KHẢO (số trang tuyệt đối)
    $c1 = $null; $ref = $null
    foreach ($p in $doc.Paragraphs) {
        $s = $p.Range.Text.Trim()
        if (-not $c1 -and $s -match '^CH\S+ 1\.') { $c1 = $p.Range.Information(3) }
        if ($s -match '^T\S+ LI\S+U THAM KH\S+O$') { $ref = $p.Range.Information(3) }
    }
    Write-Output "TOTAL_PAGES=$pages CH1_PAGE=$c1 REF_PAGE=$ref"
    $doc.Close($true)
} finally {
    $word.Quit()
}
