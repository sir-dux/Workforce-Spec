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

foreach ($f in $files) {
  $content = Get-Content -LiteralPath $f -Raw
  
  $emDash = ($content -split [char]0x2014).Count - 1
  $arrow = ($content -split [char]0x2192).Count - 1
  $enDash = ($content -split [char]0x2013).Count - 1
  $section = ($content -split [char]0x00A7).Count - 1
  
  # Check for remaining mojibake by looking for the specific byte patterns
  $bytes = [System.Text.Encoding]::UTF8.GetBytes($content)
  $mojibakeFound = $false
  for ($i = 0; $i -lt $bytes.Length - 2; $i++) {
    # Check for C3 A2 E2 82 AC (UTF-8 of â€) or similar mojibake sequences
    if ($bytes[$i] -eq 0xC3 -and $bytes[$i+1] -eq 0xA2) {
      $mojibakeFound = $true
      break
    }
  }
  
  $name = $f.Split('\')[-1]
  Write-Host "${name}: em-dash=$emDash arrow=$arrow en-dash=$enDash section=$section mojibake_remaining=$mojibakeFound"
}
