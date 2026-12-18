<#
.SYNOPSIS
PowerShell runner for standalone skill repository pmg-mvp-scope-cutting-razor.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pmg-mvp-scope-cutting-razor'
)

$ErrorActionPreference = 'Stop'
$SkillId = '256'
$SkillSlug = 'pmg-mvp-scope-cutting-razor'
$RepoUrl = 'https://github.com/vbc-official/pmg-mvp-scope-cutting-razor.git'

$RequiredInputs = @(
    @{ Field = 'Proposed v1 Feature List'; Detail = 'Current list of epics or user stories with rough engineering effort estimates.' },
    @{ Field = 'Target Appetite / Deadline'; Detail = 'Fixed timebox or resource budget (e.g., 2 engineers for 4 weeks).' },
    @{ Field = 'Core Value Hypothesis'; Detail = 'The single primary job or aha-moment the MVP must prove.' },
    @{ Field = 'Quality & Compliance Floor'; Detail = 'Non-negotiable security, data integrity, or legal requirements that cannot be cut.' }
)
$Checklist = @(
    'Core Value Loop diagram showing the 3 to 5 essential v1 steps.',
    'MoSCoW-classified feature table with Must-Have effort fitting <= 70% of appetite.',
    'Manual/Concierge substitution plan for deferred operational workflows.',
    'v1.1 Fast-Follow backlog with data-driven triggers for when to build each cut item.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Cutting MVP Scope Without Losing Core Value Using the Scope Razor'
            Category = 'Product Management & Agile'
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
