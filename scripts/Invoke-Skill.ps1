<#
.SYNOPSIS
PowerShell runner for standalone skill repository str-working-capital-ar-ap-cycle.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/str-working-capital-ar-ap-cycle'
)

$ErrorActionPreference = 'Stop'
$SkillId = '398'
$SkillSlug = 'str-working-capital-ar-ap-cycle'
$RepoUrl = 'https://github.com/vbc-official/str-working-capital-ar-ap-cycle.git'

$RequiredInputs = @(
    @{ Field = 'AR & AP Aging Reports'; Detail = 'Open invoices and vendor bills bucketed by Current, 1-30, 31-60, 61-90, and 90+ days.' },
    @{ Field = 'Credit & Payment Terms'; Detail = 'Standard customer payment terms (Due on Receipt, Net 15/30/60) and supplier terms.' },
    @{ Field = 'Annualized Revenue & COGS'; Detail = 'Trailing 12-month credit sales and COGS for DSO/DPO/DIO calculation.' },
    @{ Field = 'Billing Workflow'; Detail = 'Current invoice generation, PO/portal submission, and collections follow-up process.' }
)
$Checklist = @(
    'Baseline DSO, DPO, DIO, and Cash Conversion Cycle scorecard',
    'Prioritized overdue AR collections action list',
    'Automated invoicing and 4-step dunning sequence templates',
    'Vendor AP term negotiation and twice-monthly payment schedule'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Shortening Cash Conversion Cycles via AR/AP Terms and Collections'
            Category = 'Startup, SaaS & Business Finance'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
