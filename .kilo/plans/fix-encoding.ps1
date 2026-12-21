$files = @(
  "C:\Users\College Worksplace\Desktop\Workforce Spec\REVIEW.md",
  "C:\Users\College Worksplace\Desktop\Workforce Spec\docs\integration-points.md",
  "C:\Users\College Worksplace\Desktop\Workforce Spec\README.md",
  "C:\Users\College Worksplace\Desktop\Workforce Spec\docs\README.md",
  "C:\Users\College Worksplace\Desktop\Workforce Spec\ARCHITECTURE.md",
  "C:\Users\College Worksplace\Desktop\Workforce Spec\RELATIONSHIP_AUDIT.md",
  "C:\Users\College Worksplace\Desktop\Workforce Spec\AUDIT_PROCEDURE.md",
  "C:\Users\College Worksplace\Desktop\Workforce Spec\DOCUMENTATION_STANDARD.md",
  "C:\Users\College Worksplace\Desktop\Workforce Spec\GOVERNANCE.md"
)

$totalFixed = 0

foreach ($f in $files) {
  $bytes = [System.IO.File]::ReadAllBytes($f)
  $origBytes = $bytes.Clone()
  
  # Mojibake byte sequences (Windows-1252 misread of UTF-8) -> correct UTF-8 bytes
  # â€” (E2 80 94 misread as Windows-1252) -> — (E2 80 94 correct UTF-8)
  # â†’ (E2 86 92 misread) -> → (E2 86 92)
  # â€“ (E2 80 93 misread) -> – (E2 80 93)
  # Â§ (C2 A7 misread) -> § (C2 A7)
  
  # Since the file was read as UTF-8 but contains misencoded bytes, we need to:
  # 1. Read as raw bytes
  # 2. Find the mojibake byte sequences and replace with correct UTF-8
  
  # Actually, the file content when read with Get-Content -Raw already has the wrong characters
  # Let's work with the string content and replace the mojibake character sequences
  
  $content = [System.Text.Encoding]::UTF8.GetString($bytes)
  $origContent = $content
  
  # These are the mojibake strings as they appear in the corrupted files
  $mojibakeEmDash = [char]0xE2 + [char]0x80 + [char]0x94  # This won't work either
  
  # Let's just read as latin-1 and reinterpret as UTF-8
  # Actually, the simplest approach: read raw bytes, find the misencoded sequences
  
  # The file bytes contain: C3 A2 E2 82 AC E2 80 9D (â€”) instead of E2 80 94 (—)
  # So we need to find C3 A2 E2 82 AC E2 80 9D and replace with E2 80 94
  
  # Let me use a different approach - use string replace with the actual mojibake chars
  # I'll construct them from their byte values
  
  $emDashMojibake = [System.Text.Encoding]::GetEncoding('Windows-1252').GetString([byte[]](0xE2, 0x80, 0x94))
  $arrowMojibake = [System.Text.Encoding]::GetEncoding('Windows-1252').GetString([byte[]](0xE2, 0x86, 0x92))
  $enDashMojibake = [System.Text.Encoding]::GetEncoding('Windows-1252').GetString([byte[]](0xE2, 0x80, 0x93))
  $sectionMojibake = [System.Text.Encoding]::GetEncoding('Windows-1252').GetString([byte[]](0xC2, 0xA7))
  
  $emDashCorrect = [char]0x2014
  $arrowCorrect = [char]0x2192
  $enDashCorrect = [char]0x2013
  $sectionCorrect = [char]0x00A7
  
  $content = $content -replace [Regex]::Escape($emDashMojibake), $emDashCorrect
  $content = $content -replace [Regex]::Escape($arrowMojibake), $arrowCorrect
  $content = $content -replace [Regex]::Escape($enDashMojibake), $enDashCorrect
  $content = $content -replace [Regex]::Escape($sectionMojibake), $sectionCorrect
  
  if ($content -ne $origContent) {
    $newBytes = [System.Text.Encoding]::UTF8.GetBytes($content)
    [System.IO.File]::WriteAllBytes($f, $newBytes)
    $fixedCount = 0
    Write-Host "Fixed encoding: $($f.Split('\')[-1])"
    $totalFixed++
  } else {
    Write-Host "No changes: $($f.Split('\')[-1])"
  }
}

Write-Host "Total files fixed: $totalFixed"
