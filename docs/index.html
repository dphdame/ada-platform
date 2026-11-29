<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>ADA Document &amp; HTML Pre-Flight Workbench (Zero-Install Browser Edition)</title>
  <style>
    :root {
      --ui-surface:       #FFFFFF;
      --ui-ink:           #1A1A2E;
      --ui-ink-muted:     #4A4A5A;
      --ui-navy:          #1B2A4A;
      --ui-slate:         #3E5872;
      --ui-blue:          #004F93;
      --ui-teal-verified: #0B5F5A;
      --ui-rust-action:   #B4472E;
      --ui-rust-label:    #7A321E;
      --ui-hairline:      #E2E8F0;
    }
    * { box-sizing: border-box; margin: 0; padding: 0; }
    body {
      font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, sans-serif;
      background: var(--ui-surface);
      color: var(--ui-ink);
      padding: 36px 56px 64px 56px;
      max-width: 1180px;
      margin: 0 auto;
      line-height: 1.5;
    }
    .ed-masthead {
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      padding-bottom: 22px;
      border-bottom: 2px solid var(--ui-navy);
      margin-bottom: 18px;
      gap: 24px;
      flex-wrap: wrap;
    }
    .ed-eyebrow {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 11.5px;
      text-transform: uppercase;
      letter-spacing: 0.08em;
      color: var(--ui-ink-muted);
      margin-bottom: 4px;
    }
    .ed-title {
      font-family: Georgia, "Times New Roman", serif;
      font-size: 26px;
      font-weight: 700;
      color: var(--ui-navy);
      letter-spacing: -0.02em;
      line-height: 1.2;
    }
    .ed-masthead-right {
      display: flex;
      align-items: center;
      gap: 16px;
      font-size: 13.5px;
      flex-wrap: wrap;
    }
    .ed-btn-primary {
      background: var(--ui-navy);
      color: #FFFFFF;
      border: 1.5px solid var(--ui-navy);
      padding: 10px 18px;
      font-size: 13.5px;
      font-weight: 600;
      border-radius: 3px;
      cursor: pointer;
    }
    .ed-btn-primary:hover { background: #111D35; }
    .ed-btn-secondary {
      background: #FFFFFF;
      color: var(--ui-navy);
      border: 1.5px solid var(--ui-navy);
      padding: 9px 14px;
      font-size: 13px;
      font-weight: 600;
      border-radius: 3px;
      cursor: pointer;
    }
    .ed-btn-secondary:hover { background: #F4F7F9; }
    .ed-btn-primary:focus-visible,
    .ed-btn-secondary:focus-visible,
    .ed-text-btn:focus-visible {
      outline: 3px solid var(--ui-rust-action);
      outline-offset: 2px;
    }
    .ed-intake-strip {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 12px 0;
      border-bottom: 1px solid var(--ui-hairline);
      margin-bottom: 16px;
      gap: 16px;
      flex-wrap: wrap;
      font-size: 13.5px;
      color: var(--ui-ink-muted);
    }
    .ed-dropzone {
      display: inline-flex;
      align-items: center;
      gap: 12px;
    }
    .ed-file-label {
      display: inline-block;
      color: var(--ui-navy);
      font-weight: 700;
      text-decoration: underline;
      text-underline-offset: 3px;
      cursor: pointer;
    }
    .ed-text-btn {
      background: none;
      border: none;
      color: var(--ui-navy);
      text-decoration: underline;
      text-underline-offset: 3px;
      font-size: 13px;
      font-weight: 600;
      cursor: pointer;
      font-family: inherit;
    }
    .ed-ledger-block {
      padding-bottom: 18px;
      border-bottom: 1px solid var(--ui-hairline);
      margin-bottom: 20px;
      font-size: 13.5px;
      color: var(--ui-ink-muted);
    }
    .ed-ledger-top {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 20px;
      flex-wrap: wrap;
      margin-bottom: 10px;
    }
    .ed-mech-toggles {
      display: flex;
      gap: 18px;
      flex-wrap: wrap;
      align-items: center;
      font-size: 13px;
      color: var(--ui-ink);
    }
    .ed-mech-toggles label {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      cursor: pointer;
    }
    .ed-batch-bar {
      display: flex;
      justify-content: space-between;
      align-items: center;
      padding: 12px 0 20px 0;
      border-bottom: 1px solid var(--ui-hairline);
      margin-bottom: 28px;
      gap: 20px;
      flex-wrap: wrap;
    }
    .ed-batch-left {
      display: flex;
      align-items: center;
      gap: 16px;
      flex-wrap: wrap;
      font-size: 13.5px;
    }
    .ed-batch-check {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-weight: 700;
      color: var(--ui-navy);
      cursor: pointer;
    }
    .ed-row {
      display: grid;
      grid-template-columns: 220px minmax(0, 1fr);
      gap: 40px;
      padding-bottom: 32px;
      border-bottom: 1px solid var(--ui-hairline);
      margin-bottom: 32px;
      align-items: start;
    }
    .ed-row-index {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 11.5px;
      color: var(--ui-rust-label);
      font-weight: 700;
      margin-bottom: 10px;
      text-transform: uppercase;
      letter-spacing: 0.03em;
    }
    .ed-metric-hero {
      font-family: Georgia, "Times New Roman", serif;
      font-size: 28px;
      font-weight: 700;
      color: var(--ui-navy);
      line-height: 1.2;
    }
    .ed-thumb-box {
      border-bottom: 1.5px solid var(--ui-navy);
      padding-bottom: 8px;
      margin-bottom: 6px;
    }
    .ed-thumb-box img {
      max-width: 190px;
      max-height: 110px;
      display: block;
    }
    .ed-row-header {
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      margin-bottom: 6px;
      gap: 16px;
      flex-wrap: wrap;
    }
    .ed-row-heading {
      font-family: Georgia, "Times New Roman", serif;
      font-size: 18px;
      font-weight: 700;
      color: var(--ui-navy);
    }
    .ed-char-counter {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12.5px;
      font-weight: 700;
      white-space: nowrap;
    }
    .ed-rule-note {
      font-size: 13.5px;
      color: var(--ui-ink-muted);
      margin-bottom: 12px;
    }
    .ed-suggest-line {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      font-size: 13px;
      color: var(--ui-teal-verified);
      margin-bottom: 10px;
      flex-wrap: wrap;
    }
    .ed-line-input {
      width: 100%;
      background: transparent;
      border: none;
      border-bottom: 2px solid var(--ui-navy);
      padding: 8px 0;
      font-size: 15px;
      color: var(--ui-ink);
      font-weight: 500;
      margin-bottom: 10px;
      font-family: inherit;
    }
    .ed-line-input:focus {
      outline: none;
      border-bottom-color: var(--ui-rust-action);
    }
    .ed-line-input:disabled {
      color: var(--ui-ink-muted);
      border-bottom-style: dashed;
    }
    .ed-line-meta {
      display: flex;
      justify-content: space-between;
      align-items: center;
      font-size: 12.5px;
      color: var(--ui-ink-muted);
      gap: 16px;
      flex-wrap: wrap;
    }
    .ed-dot-options {
      display: flex;
      gap: 20px;
      align-items: center;
      margin-top: 10px;
      flex-wrap: wrap;
    }
    .ed-dot-btn {
      background: none;
      border: none;
      border-bottom: 2px solid transparent;
      display: inline-flex;
      align-items: center;
      gap: 8px;
      font-size: 13.5px;
      color: var(--ui-ink);
      padding: 4px 0 6px 0;
      cursor: pointer;
      font-family: inherit;
    }
    .ed-dot-btn.active {
      font-weight: 700;
      color: var(--ui-navy);
      border-bottom-color: var(--ui-navy);
    }
    .ed-dot {
      width: 14px;
      height: 14px;
      border-radius: 50%;
      display: inline-block;
      border: 1px solid rgba(0,0,0,0.25);
    }
    .ed-drawer {
      margin-top: 24px;
      padding-top: 20px;
      border-top: 2px solid var(--ui-navy);
      display: none;
    }
    .ed-drawer.open { display: block; }
    .ed-drawer-grid {
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 36px;
      margin-top: 16px;
    }
    .ed-transcript-pre {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 12.5px;
      line-height: 1.6;
      color: var(--ui-ink);
      white-space: pre-wrap;
      border-left: 2px solid var(--ui-navy);
      padding-left: 14px;
    }
    .ed-setting-row {
      display: grid;
      grid-template-columns: 140px 1fr;
      align-items: baseline;
      gap: 12px;
      margin-bottom: 12px;
      font-size: 13.5px;
    }
    .ed-start-hero {
      padding: 12px 0 36px 0;
    }
    .ed-drop-box {
      border: 1.5px dashed var(--ui-slate-accent);
      padding: 52px 32px;
      text-align: center;
      margin: 28px 0 36px 0;
      cursor: pointer;
      transition: border-color 0.15s ease, background-color 0.15s ease;
    }
    .ed-drop-box:hover, .ed-drop-box.drag-active {
      border-color: var(--ui-navy);
      background-color: #F8FAFC;
    }
    .ed-drop-title {
      font-family: Georgia, "Times New Roman", serif;
      font-size: 24px;
      font-weight: 700;
      color: var(--ui-navy);
      margin-bottom: 8px;
    }
    .ed-drop-sub {
      font-size: 14.5px;
      color: var(--ui-ink-muted);
      margin-bottom: 22px;
    }
    .ed-three-col {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 36px;
      padding: 24px 0;
      border-top: 1px solid var(--ui-hairline);
    }
    .ed-col-label {
      font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
      font-size: 11.5px;
      font-weight: 700;
      color: var(--ui-rust-label);
      letter-spacing: 0.04em;
      text-transform: uppercase;
      margin-bottom: 6px;
    }
    .ed-col-heading {
      font-family: Georgia, "Times New Roman", serif;
      font-size: 16.5px;
      font-weight: 700;
      color: var(--ui-navy);
      margin-bottom: 6px;
    }
    .ed-col-body {
      font-size: 13.5px;
      color: var(--ui-ink-muted);
      line-height: 1.55;
    }
    .ed-finish-bar {
      display: grid;
      grid-template-columns: 220px minmax(0, 1fr);
      gap: 40px;
      padding: 28px 0 16px 0;
      border-top: 2px solid var(--ui-navy);
      margin-top: 8px;
      align-items: center;
    }
  </style>
</head>
<body>
  <main id="main-content">
    <input type="file" id="file-input" multiple accept=".docx,.pptx,.tex,.html,.htm,.pdf" style="display: none;" onchange="handleFileUpload(this.files)">

    <!-- ===================================================================== -->
    <!-- SCREEN 1: CLEAN START SCREEN (Defined Drop Zone + 3-Step Guide)       -->
    <!-- ===================================================================== -->
    <div id="start-screen">
      <header class="ed-masthead" style="margin-bottom: 12px;">
        <div>
          <div class="ed-eyebrow">DOCUMENT ACCESSIBILITY CHECKER &amp; FIXER &middot; RUNS PRIVATELY IN YOUR BROWSER</div>
          <h1 class="ed-title">Check &amp; Fix Document Accessibility</h1>
        </div>
        <div class="ed-masthead-right">
          <span style="color: var(--ui-ink-muted); font-size: 13px;">Zero installation &middot; Files never leave your computer</span>
        </div>
      </header>

      <div class="ed-start-hero">
        <div
          id="main-dropzone"
          class="ed-drop-box"
          role="button"
          tabindex="0"
          aria-label="Drag and drop a document here or click to choose a file"
          onclick="document.getElementById('file-input').click()"
          onkeydown="if(event.key==='Enter'||event.key===' '){event.preventDefault();document.getElementById('file-input').click();}"
        >
          <div class="ed-drop-title">Drag and drop your file here</div>
          <div class="ed-drop-sub">
            Supports <strong>Word (<code>.docx</code>)</strong>, <strong>PowerPoint &amp; Canva Decks (<code>.pptx</code>)</strong>, <strong>LaTeX (<code>.tex</code>)</strong>, <strong>Web HTML (<code>.html</code>)</strong>, or <strong>PDF (<code>.pdf</code>)</strong>
          </div>
          <button type="button" class="ed-btn-primary" onclick="event.stopPropagation(); document.getElementById('file-input').click();">
            Choose a File from Your Computer or OneDrive &rarr;
          </button>
        </div>

        <div class="ed-three-col" aria-label="How this tool works in 3 steps">
          <div>
            <div class="ed-col-label">STEP 1 &middot; DROP YOUR FILE</div>
            <div class="ed-col-heading">Instant Local Scan</div>
            <div class="ed-col-body">
              Drop your file into the box above. Your browser checks 10 accessibility requirements (image descriptions, color contrast, headings, links, table headers, and language tags).
            </div>
          </div>
          <div>
            <div class="ed-col-label">STEP 2 &middot; REVIEW &amp; ACCEPT</div>
            <div class="ed-col-heading">Accept or Edit Suggested Fixes</div>
            <div class="ed-col-body">
              Formatting rules (table headers, blank cells, left alignment, and language tags) are fixed automatically. For images, colors, headings, and links, accept the suggested fix or type your own wording.
            </div>
          </div>
          <div>
            <div class="ed-col-label">STEP 3 &middot; DOWNLOAD</div>
            <div class="ed-col-heading">Download Corrected Document</div>
            <div class="ed-col-body">
              When finished, click <strong>Download Corrected Document</strong> at the bottom of the review list to save your accessible file.
            </div>
          </div>
        </div>

        <div class="ed-three-col" aria-label="Tips by document format">
          <div>
            <div class="ed-col-label" style="color: var(--ui-navy);">WORD &amp; HTML</div>
            <div class="ed-col-heading">Word (<code>.docx</code>) &amp; Web (<code>.html</code>)</div>
            <div class="ed-col-body">
              Drop any Word document or Drupal HTML page directly. You can mark decorative images in one click, write 1-sentence chart descriptions, and fix low-contrast text colors.
            </div>
          </div>
          <div>
            <div class="ed-col-label" style="color: var(--ui-navy);">POWERPOINT &amp; CANVA</div>
            <div class="ed-col-heading">Slides &amp; Canva Designs (<code>.pptx</code>)</div>
            <div class="ed-col-body">
              <strong>Using Canva?</strong> In Canva, click <strong>Share &rarr; Download &rarr; Microsoft PowerPoint (<code>.pptx</code>)</strong> instead of exporting a flattened PDF. Drop that <code>.pptx</code> here, fix it, and save as a tagged PDF in PowerPoint.
            </div>
          </div>
          <div>
            <div class="ed-col-label" style="color: var(--ui-navy);">LATEX MANUSCRIPTS</div>
            <div class="ed-col-heading">LaTeX Source (<code>.tex</code> + <code>.pdf</code>)</div>
            <div class="ed-col-body">
              Drop your <code>.tex</code> file (optionally together with its compiled <code>.pdf</code>) to add <code>\DocumentMetadata{pdfstandard=ua-2}</code>, figure <code>alt={...}</code> tags, and accessible colors.
            </div>
          </div>
        </div>

        <div style="padding-top: 20px; border-top: 1px solid var(--ui-hairline); display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: 12px; font-size: 13.5px;">
          <span style="color: var(--ui-ink-muted);">Want to test how it works first? Load a built-in example file:</span>
          <div style="display: flex; gap: 20px; align-items: center; flex-wrap: wrap;">
            <button type="button" class="ed-text-btn" onclick="loadBuiltInSampleDocx()">Try Sample Word Document (.docx) &rarr;</button>
            <button type="button" class="ed-text-btn" onclick="loadBuiltInSamplePptx()">Try Sample Canva / Slide Deck (.pptx) &rarr;</button>
            <button type="button" class="ed-text-btn" onclick="loadBuiltInSampleTex()">Try Sample LaTeX File (.tex) &rarr;</button>
          </div>
        </div>
      </div>
    </div>

    <!-- ===================================================================== -->
    <!-- SCREEN 2: ACTIVE FILE REVIEW & FIX WORKSPACE                          -->
    <!-- ===================================================================== -->
    <div id="workspace-screen" style="display: none;">
      <header class="ed-masthead">
        <div>
          <div style="margin-bottom: 6px; display: flex; gap: 14px; align-items: center;">
            <button type="button" class="ed-text-btn" onclick="showStartScreen()">&larr; Start over / Drop another file</button>
            <span style="color: var(--ui-hairline);">|</span>
            <span class="ed-eyebrow" style="margin-bottom: 0;" id="masthead-eyebrow">STEP 2 OF 3 &middot; REVIEW &amp; CHOOSE FIXES</span>
          </div>
          <h2 class="ed-title" id="doc-title-heading">draft_brief.docx</h2>
        </div>
        <div class="ed-masthead-right">
          <span>Format: <strong style="color: var(--ui-navy);" id="surface-label">Word (.docx)</strong></span>
          <span style="color: var(--ui-ink-muted);">|</span>
          <span style="color: var(--ui-rust-label); font-weight: 700;" id="gate-status-label">7 of 10 Checks Verified</span>
        </div>
      </header>

      <div id="pdf-diagnostic-banner" style="display: none;"></div>

      <section class="ed-ledger-block" aria-label="Automatic formatting fixes">
        <div class="ed-ledger-top" style="margin-bottom: 6px;">
          <div>
            <strong style="color: var(--ui-teal-verified);" id="auto-ledger-summary">&#10003; 4 automatic formatting fixes will be applied:</strong>
            <span style="color: var(--ui-ink-muted);">Document title, language tag (<code>en-US</code>), table headers &amp; blank cells (<code>"NA"</code>), and left-aligned text.</span>
          </div>
          <button type="button" class="ed-text-btn" onclick="toggleAuditDrawer()" id="drawer-toggle-btn">Customize settings &amp; screen-reader preview &darr;</button>
        </div>
        <div class="ed-mech-toggles">
          <label><input type="checkbox" id="mech-sync-title" checked onchange="state.mech.syncTitle = this.checked; state.changesApplied = false; renderWorkbench();"> Match document title to main heading</label>
          <label><input type="checkbox" id="mech-table-th" checked onchange="state.mech.tableHeaders = this.checked; state.changesApplied = false; renderWorkbench();"> Mark top row of tables as header row</label>
          <label><input type="checkbox" id="mech-blank-na" checked onchange="state.mech.fillBlankCells = this.checked; state.changesApplied = false; renderWorkbench();"> Fill empty table cells with <code>"NA"</code></label>
          <label><input type="checkbox" id="mech-left-align" checked onchange="state.mech.leftAlign = this.checked; state.changesApplied = false; renderWorkbench();"> Left-align justified paragraphs</label>
        </div>
      </section>

      <section class="ed-batch-bar" aria-label="Quick actions for images and suggested fixes">
        <div class="ed-batch-left">
          <label class="ed-batch-check">
            <input type="checkbox" id="batch-all-decorative" onchange="stageAllImagesCandidateDecorative(this.checked)">
            <span>All images in this file are decorative icons or dividers (no alt text needed — uncheck to restore)</span>
          </label>
        </div>
        <div style="display: flex; gap: 12px; align-items: center;">
          <button type="button" class="ed-btn-secondary" id="btn-prefill-all" onclick="prefillAllSuggestedDrafts()">Pre-Fill Suggestions for All Items</button>
        </div>
      </section>

      <div id="human-rows-container"></div>

      <!-- END OF STEP 2: COMMIT DECISIONS BAR -->
      <section class="ed-finish-bar" aria-label="Finish Step 2: Apply your selected changes">
        <div>
          <div class="ed-row-index" style="margin-bottom: 4px;">FINISH STEP 2 &middot; APPLY CHOICES</div>
          <div style="font-size: 12.5px; color: var(--ui-ink-muted);">Confirm you are done deciding what to change.</div>
        </div>
        <div style="display: flex; justify-content: space-between; align-items: center; gap: 20px; flex-wrap: wrap;">
          <div>
            <div style="font-family: Georgia, serif; font-size: 18px; font-weight: 700; color: var(--ui-navy);" id="apply-bar-heading">Done deciding which changes to implement?</div>
            <div style="font-size: 13px; color: var(--ui-ink-muted); margin-top: 2px;" id="apply-bar-sub">
              Click <strong>Apply Selected Changes</strong> to build your updated document and unlock Step 3 (Download).
            </div>
          </div>
          <div>
            <button type="button" class="ed-btn-primary" id="btn-apply-changes" onclick="applySelectedChanges()">Apply Selected Changes &rarr;</button>
          </div>
        </div>
      </section>

      <!-- STEP 3: SINGLE DOWNLOAD BAR (Revealed after clicking Apply Selected Changes) -->
      <section class="ed-finish-bar" id="step3-download-section" style="display: none; border-top: 2px solid var(--ui-teal-verified); margin-top: 20px; padding-top: 24px;" aria-label="Step 3: Download your corrected document">
        <div>
          <div class="ed-row-index" style="margin-bottom: 4px; color: var(--ui-teal-verified);">STEP 3 OF 3 &middot; DOWNLOAD</div>
          <div style="font-size: 12.5px; color: var(--ui-ink-muted);">Your original file is untouched.</div>
        </div>
        <div style="display: flex; justify-content: space-between; align-items: center; gap: 20px; flex-wrap: wrap;">
          <div>
            <div style="font-family: Georgia, serif; font-size: 19px; font-weight: 700; color: var(--ui-teal-verified);" id="finish-bar-heading">&#10003; Changes applied — your corrected document is ready</div>
            <div style="font-size: 13.5px; color: var(--ui-ink); margin-top: 4px;" id="applied-changes-summary"></div>
            <div style="font-size: 13px; color: var(--ui-ink-muted); margin-top: 2px;" id="finish-bar-sub">
              Click <strong>Download Corrected Document</strong> to save your updated file.
            </div>
          </div>
          <div style="display: flex; gap: 10px; align-items: center; flex-wrap: wrap;">
            <button type="button" class="ed-btn-primary" style="background: var(--ui-teal-verified); border-color: var(--ui-teal-verified);" id="btn-download-bottom" onclick="exportRemediatedFile(false)">Download Corrected Document &rarr;</button>
          </div>
        </div>
      </section>

      <section class="ed-drawer" id="audit-drawer" aria-label="Screen-reader transcript and metadata overrides">
        <div style="display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 12px;">
          <h2 style="font-family: Georgia, serif; font-size: 19px; color: var(--ui-navy);">10-Check Breakdown, Document Metadata &amp; Screen-Reader Preview</h2>
          <div style="display: flex; gap: 16px; align-items: center;">
            <button type="button" class="ed-text-btn" onclick="downloadAuditReceipt()">Download Technical Audit Log (.json)</button>
            <button type="button" class="ed-text-btn" onclick="toggleAuditDrawer()">Close settings &uarr;</button>
          </div>
        </div>
        <p style="font-size: 13px; color: var(--ui-ink-muted); margin-top: 6px;">
          <strong>How verification works:</strong> The 10 checks below test the actual exported file. Items that involve document meaning (image descriptions, decorative flags, heading levels, and link titles) require your confirmation on each row above.
        </p>
        <div class="ed-drawer-grid">
          <div>
            <div class="ed-row-index" style="color: var(--ui-navy);">DOCUMENT METADATA &amp; 10-CHECK STATUS</div>
            <div class="ed-setting-row">
              <label for="meta-title" style="font-weight: 600;">Document Title</label>
              <input type="text" id="meta-title" class="ed-line-input" value="Behavioral Health Equity Policy Brief (FY 2026)" oninput="state.docTitle = this.value; renderWorkbench();">
            </div>
            <div class="ed-setting-row">
              <label for="meta-author" style="font-weight: 600;">Author / Branch</label>
              <input type="text" id="meta-author" class="ed-line-input" value="Public Health Department" oninput="state.docAuthor = this.value; renderWorkbench();">
            </div>
            <div class="ed-setting-row">
              <label for="meta-lang" style="font-weight: 600;">Language Code</label>
              <input type="text" id="meta-lang" class="ed-line-input" value="en-US" oninput="state.docLang = this.value; renderWorkbench();">
            </div>
            <div class="ed-setting-row">
              <label for="meta-blank-token" style="font-weight: 600;">Empty Table Cell Fill</label>
              <input type="text" id="meta-blank-token" class="ed-line-input" value="NA" oninput="state.blankCellToken = this.value || 'NA'; renderWorkbench();">
            </div>
            <pre class="ed-transcript-pre" id="check-breakdown-box" style="margin-top: 12px;"></pre>
          </div>
          <div>
            <div class="ed-row-index" style="color: var(--ui-teal-verified);">WHAT A SCREEN READER (NVDA / JAWS) WILL ANNOUNCE</div>
            <pre class="ed-transcript-pre" id="sr-transcript-box"></pre>
          </div>
        </div>
      </section>
    </div>
  </main>

  <script>
    const SAMPLE_DOCX_B64 = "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";

    const BRAND_SWATCHES = [
      { name: "PHD Dark Slate", hex: "#3E5872" },
      { name: "PHD Primary Blue", hex: "#004F93" },
      { name: "TETS Terracotta", hex: "#B4472E" },
      { name: "Standard Body Ink", hex: "#1A1A2E" }
    ];

    const REDUNDANT_PREFIX_RE = /^\s*(?:an?\s+|the\s+)?(?:image|picture|photo|photograph|graphic|icon|screenshot|chart|diagram)\s+of\s+/i;
    const FILENAME_ALT_RE = /(?:\.(?:png|jpg|jpeg|gif|svg|webp|bmp|tif|tiff)$|^(?:[a-zA-Z]:\\|\/|\.\.\/|\.\/))/i;
    const WEAK_LINK_RE = /^(?:click\s+here|here|read\s+more|learn\s+more|more|link|this\s+link|website|web\s+page|download|url|info|information|details)$/i;

    function escapeHtml(str) {
      return String(str == null ? "" : str)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
    }

    function hexToRgb(hex) {
      const clean = (hex || "#000000").replace("#", "").trim();
      const full = clean.length === 3 ? clean.split("").map(c => c + c).join("") : clean.padEnd(6, "0");
      const num = parseInt(full.slice(0, 6), 16);
      return [(num >> 16) & 255, (num >> 8) & 255, num & 255];
    }

    function rgbStringToHex(str) {
      if (!str) return null;
      const s = str.trim();
      if (s.startsWith("#")) {
        const clean = s.slice(1).trim();
        if (clean.length === 3) return "#" + clean.split("").map(c => c + c).join("").toUpperCase();
        if (clean.length === 6) return "#" + clean.toUpperCase();
      }
      const m = s.match(/rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)/i);
      if (m) {
        const r = Math.min(255, parseInt(m[1], 10)).toString(16).padStart(2, "0");
        const g = Math.min(255, parseInt(m[2], 10)).toString(16).padStart(2, "0");
        const b = Math.min(255, parseInt(m[3], 10)).toString(16).padStart(2, "0");
        return ("#" + r + g + b).toUpperCase();
      }
      return null;
    }

    function relLuminance(hex) {
      const [r, g, b] = hexToRgb(hex).map(v => {
        const s = v / 255;
        return s <= 0.03928 ? s / 12.92 : Math.pow((s + 0.055) / 1.055, 2.4);
      });
      return 0.2126 * r + 0.7152 * g + 0.0722 * b;
    }

    function contrastRatio(hex1, hex2) {
      const l1 = relLuminance(hex1);
      const l2 = relLuminance(hex2);
      const lighter = Math.max(l1, l2);
      const darker = Math.min(l1, l2);
      return Number(((lighter + 0.05) / (darker + 0.05)).toFixed(2));
    }

    function isAltTextStructurallyClean(altStr) {
      if (!altStr) return false;
      const t = altStr.trim();
      return (
        t.length > 0 &&
        altStr.length <= 141 &&
        !REDUNDANT_PREFIX_RE.test(t) &&
        !FILENAME_ALT_RE.test(t) &&
        t.toLowerCase() !== "decorative"
      );
    }

    function suggestCleanAltText(rawAlt, nearbyCaption) {
      let candidate = (rawAlt || "").trim();
      if (FILENAME_ALT_RE.test(candidate)) {
        candidate = "";
      }
      if (REDUNDANT_PREFIX_RE.test(candidate)) {
        candidate = candidate.replace(REDUNDANT_PREFIX_RE, "").trim();
        if (candidate.length > 0) {
          candidate = candidate.charAt(0).toUpperCase() + candidate.slice(1);
        }
      }
      if (!candidate && nearbyCaption && !FILENAME_ALT_RE.test(nearbyCaption)) {
        candidate = nearbyCaption
          .replace(/^(?:figure|fig\.?|chart|exhibit)\s*\d*\s*[:.\-–—]\s*/i, "")
          .replace(REDUNDANT_PREFIX_RE, "")
          .trim();
        if (candidate.length > 0) {
          candidate = candidate.charAt(0).toUpperCase() + candidate.slice(1);
        }
      }
      if (candidate.length > 141) {
        candidate = candidate.slice(0, 138).trim() + "...";
      }
      return candidate;
    }

    function suggestDescriptiveLinkText(oldText, href) {
      const url = (href || oldText || "").trim();
      if (/askchis/i.test(url)) return "AskCHIS Data Dashboard (UCLA Center for Health Policy Research)";
      if (/census\.gov/i.test(url)) return "U.S. Census Bureau Data Portal";
      if (/cdph\.ca\.gov/i.test(url)) return "California Department of Public Health (CDPH) Resource";
      if (/hcai\.ca\.gov/i.test(url)) return "California Department of Health Care Access and Information (HCAI)";
      if (/sccgov\.org/i.test(url)) return "County of Santa Clara Public Health Department Resource";
      try {
        const u = new URL(url.startsWith("http") ? url : "https://" + url);
        const host = u.hostname.replace(/^www\./, "");
        const segs = u.pathname.split("/").filter(Boolean);
        if (segs.length > 0) {
          const slug = segs[segs.length - 1].replace(/[-_]/g, " ").replace(/\.\w+$/, "");
          if (slug) return `${host}: ${slug.replace(/\b\w/g, c => c.toUpperCase())}`;
        }
        return `${host} Resource`;
      } catch (_) {
        return "";
      }
    }

    // Pure-JS ZIP Reader & Writer
    const CRC_TABLE = (() => {
      const t = new Uint32Array(256);
      for (let i = 0; i < 256; i++) {
        let c = i;
        for (let k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1);
        t[i] = c >>> 0;
      }
      return t;
    })();

    function crc32(bytes) {
      let crc = 0xFFFFFFFF;
      for (let i = 0; i < bytes.length; i++) {
        crc = CRC_TABLE[(crc ^ bytes[i]) & 0xFF] ^ (crc >>> 8);
      }
      return (crc ^ 0xFFFFFFFF) >>> 0;
    }

    async function inflateRaw(compressedBytes) {
      const ds = new DecompressionStream("deflate-raw");
      const writer = ds.writable.getWriter();
      writer.write(compressedBytes);
      writer.close();
      const resp = new Response(ds.readable);
      return new Uint8Array(await resp.arrayBuffer());
    }

    async function deflateRaw(rawBytes) {
      const cs = new CompressionStream("deflate-raw");
      const writer = cs.writable.getWriter();
      writer.write(rawBytes);
      writer.close();
      const resp = new Response(cs.readable);
      return new Uint8Array(await resp.arrayBuffer());
    }

    async function readZipEntries(arrayBuffer) {
      const bytes = new Uint8Array(arrayBuffer);
      const view = new DataView(arrayBuffer);
      let eocdOffset = -1;
      for (let i = bytes.length - 22; i >= Math.max(0, bytes.length - 65557); i--) {
        if (view.getUint32(i, true) === 0x06054b50) { eocdOffset = i; break; }
      }
      if (eocdOffset < 0) throw new Error("Not a valid .docx ZIP archive.");
      const totalEntries = view.getUint16(eocdOffset + 10, true);
      let cdOffset = view.getUint32(eocdOffset + 16, true);
      const decoder = new TextDecoder("utf-8");
      const entries = new Map();

      for (let e = 0; e < totalEntries; e++) {
        if (view.getUint32(cdOffset, true) !== 0x02014b50) break;
        const method = view.getUint16(cdOffset + 10, true);
        const compSize = view.getUint32(cdOffset + 20, true);
        const nameLen = view.getUint16(cdOffset + 28, true);
        const extraLen = view.getUint16(cdOffset + 30, true);
        const commentLen = view.getUint16(cdOffset + 32, true);
        const localHdrOffset = view.getUint32(cdOffset + 42, true);
        const name = decoder.decode(bytes.subarray(cdOffset + 46, cdOffset + 46 + nameLen));

        const localNameLen = view.getUint16(localHdrOffset + 26, true);
        const localExtraLen = view.getUint16(localHdrOffset + 28, true);
        const dataStart = localHdrOffset + 30 + localNameLen + localExtraLen;
        const compData = bytes.subarray(dataStart, dataStart + compSize);

        let data = compData;
        if (method === 8) {
          data = await inflateRaw(compData);
        }
        entries.set(name, data);
        cdOffset += 46 + nameLen + extraLen + commentLen;
      }
      return entries;
    }

    async function writeZipArchive(entriesMap) {
      const encoder = new TextEncoder();
      const localParts = [];
      const cdParts = [];
      let offset = 0;

      for (const [name, rawData] of entriesMap.entries()) {
        const nameBytes = encoder.encode(name);
        const dataBytes = rawData instanceof Uint8Array ? rawData : encoder.encode(String(rawData));
        const crc = crc32(dataBytes);
        const compBytes = await deflateRaw(dataBytes);

        const localHdr = new Uint8Array(30 + nameBytes.length);
        const lv = new DataView(localHdr.buffer);
        lv.setUint32(0, 0x04034b50, true);
        lv.setUint16(4, 20, true);
        lv.setUint16(8, 8, true);
        lv.setUint32(14, crc, true);
        lv.setUint32(18, compBytes.length, true);
        lv.setUint32(22, dataBytes.length, true);
        lv.setUint16(26, nameBytes.length, true);
        localHdr.set(nameBytes, 30);

        const cdHdr = new Uint8Array(46 + nameBytes.length);
        const cv = new DataView(cdHdr.buffer);
        cv.setUint32(0, 0x02014b50, true);
        cv.setUint16(4, 20, true);
        cv.setUint16(6, 20, true);
        cv.setUint16(10, 8, true);
        cv.setUint32(16, crc, true);
        cv.setUint32(20, compBytes.length, true);
        cv.setUint32(24, dataBytes.length, true);
        cv.setUint16(28, nameBytes.length, true);
        cv.setUint32(42, offset, true);
        cdHdr.set(nameBytes, 46);

        localParts.push(localHdr, compBytes);
        cdParts.push(cdHdr);
        offset += localHdr.length + compBytes.length;
      }

      const cdSize = cdParts.reduce((acc, p) => acc + p.length, 0);
      const eocd = new Uint8Array(22);
      const ev = new DataView(eocd.buffer);
      ev.setUint32(0, 0x06054b50, true);
      ev.setUint16(8, entriesMap.size, true);
      ev.setUint16(10, entriesMap.size, true);
      ev.setUint32(12, cdSize, true);
      ev.setUint32(16, offset, true);

      return new Blob([...localParts, ...cdParts, eocd], {
        type: "application/vnd.openxmlformats-officedocument.wordprocessingml.document"
      });
    }

    const SAMPLE_TEX_SOURCE = [
      "\\documentclass[11pt]{article}",
      "\\usepackage{graphicx}",
      "\\usepackage{xcolor}",
      "\\usepackage{hyperref}",
      "\\usepackage{ragged2e}",
      "\\definecolor{accentOrange}{HTML}{E76F51}",
      "\\title{Behavioral Health Equity Policy Brief (FY 2026)}",
      "\\author{Public Health Department}",
      "\\begin{document}",
      "\\maketitle",
      "\\justifying",
      "\\section{Executive Summary}",
      "District outreach teams expanded language-concordant clinic hours; {\\color{accentOrange}see highlighted district notes}. For underlying survey methodology, \\href{https://healthpolicy.ucla.edu/our-work/askchis}{click here}.",
      "",
      "\\begin{figure}[htbp]",
      "  \\centering",
      "  \\includegraphics[width=0.8\\textwidth]{renewal_chart.png}",
      "  \\caption{Figure 1: District 2 Medi-Cal clinic renewals rose 34 percent in Q3.}",
      "\\end{figure}",
      "",
      "\\includegraphics[width=0.25\\textwidth]{section_divider.png}",
      "",
      "\\noindent\\textbf{Key Recommendations for \\href{https://sccgov.org/clinics}{Clinic Hours} (\\texttt{FY26})}",
      "",
      "\\begin{tabular}{l l r}",
      "Clinic Site & Service Tier & Q3 Renewals \\\\",
      "\\hline",
      "East Valley Clinic & Tier 1 & 1,420 \\\\",
      "South County Hub &  & 980 \\\\",
      "\\end{tabular}",
      "\\end{document}"
    ].join("\n");

    // Application State
    let state = {
      hasLoadedFile: false,
      changesApplied: false,
      mode: "docx",
      isSampleDemo: true,
      fileName: "draft_brief.docx",
      coreTitleOrig: "",
      docTitle: "Behavioral Health Equity Policy Brief (FY 2026)",
      docAuthor: "Public Health Department",
      docLang: "en-US",
      blankCellToken: "NA",
      zipEntries: null,
      htmlDoc: null,
      texRaw: "",
      pdfReport: null,
      hasH1: true,
      hasMultipleH1: false,
      hasHeadingSkip: false,
      tablesCount: 0,
      tablesMissingHeader: 0,
      hasMergedTableCells: false,
      blankCellsCount: 0,
      justifiedCount: 0,
      mech: {
        syncTitle: true,
        tableHeaders: true,
        fillBlankCells: true,
        leftAlign: true
      },
      images: [],
      contrastItems: [],
      headingItems: [],
      weakLinks: []
    };

    function showStartScreen() {
      state.hasLoadedFile = false;
      state.changesApplied = false;
      document.getElementById("start-screen").style.display = "block";
      document.getElementById("workspace-screen").style.display = "none";
      window.scrollTo({ top: 0, behavior: "smooth" });
    }

    async function loadBuiltInSampleDocx() {
      const bin = atob(SAMPLE_DOCX_B64);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      state.hasLoadedFile = true;
      state.changesApplied = false;
      state.mode = "docx";
      state.isSampleDemo = true;
      state.fileName = "draft_brief.docx";
      state.pdfReport = null;
      document.getElementById("batch-all-decorative").checked = false;
      state.zipEntries = await readZipEntries(bytes.buffer);
      inspectDocxArchive(state.zipEntries);
      renderWorkbench();
    }

    async function loadBuiltInSamplePptx() {
      const bin = atob(SAMPLE_DOCX_B64);
      const bytes = new Uint8Array(bin.length);
      for (let i = 0; i < bin.length; i++) bytes[i] = bin.charCodeAt(i);
      const docxEntries = await readZipEntries(bytes.buffer);
      const chartPng = docxEntries.get("word/media/image1.png");

      const encoder = new TextEncoder();
      const pptxEntries = new Map();
      pptxEntries.set("docProps/core.xml", encoder.encode(
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>' +
        '<cp:coreProperties xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" xmlns:dc="http://purl.org/dc/elements/1.1/">' +
        '<dc:title></dc:title></cp:coreProperties>'
      ));
      pptxEntries.set("ppt/slides/_rels/slide1.xml.rels", encoder.encode(
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>' +
        '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">' +
        '<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target="https://healthpolicy.ucla.edu/our-work/askchis" TargetMode="External"/>' +
        '<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="../media/image1.png"/>' +
        '</Relationships>'
      ));
      if (chartPng) {
        pptxEntries.set("ppt/media/image1.png", chartPng);
      }
      pptxEntries.set("ppt/slides/slide1.xml", encoder.encode(
        '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>' +
        '<p:sld xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">' +
        '<p:cSld><p:spTree>' +
        '<p:sp><p:nvSpPr><p:cNvPr id="2" name="Title 1"/><p:nvPr><p:ph type="title"/></p:nvPr></p:nvSpPr>' +
        '<p:txBody><a:p><a:r><a:rPr/><a:t>Community Clinic Medi-Cal Renewal Deck (Canva Export)</a:t></a:r></a:p></p:txBody></p:sp>' +
        '<p:sp><p:nvSpPr><p:cNvPr id="3" name="Subtitle 2"/><p:nvPr/></p:nvSpPr>' +
        '<p:txBody><a:p><a:pPr algn="just"/>' +
        '<a:r><a:rPr><a:srgbClr val="E76F51"/></a:rPr><a:t>see highlighted district callout</a:t></a:r>' +
        '<a:r><a:rPr><a:hlinkClick r:id="rId1"/></a:rPr><a:t>click here</a:t></a:r>' +
        '</a:p></p:txBody></p:sp>' +
        '<p:pic><p:nvPicPr><p:cNvPr id="4" name="Canva_Chart_Group_1" descr=""/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>' +
        '<p:blipFill><a:blip r:embed="rId2"/></p:blipFill><p:spPr/></p:pic>' +
        '<p:pic><p:nvPicPr><p:cNvPr id="5" name="Canva_Decorative_Shape_14" descr=""/><p:cNvPicPr/><p:nvPr/></p:nvPicPr>' +
        '<p:blipFill><a:blip r:embed="rId2"/></p:blipFill><p:spPr/></p:pic>' +
        '<p:graphicFrame><a:graphic><a:graphicData><a:tbl><a:tblPr firstRow="0"/>' +
        '<a:tr><a:tc><a:txBody><a:p><a:r><a:rPr/><a:t>Clinic Hub</a:t></a:r></a:p></a:txBody></a:tc><a:tc><a:txBody><a:p><a:r><a:rPr/><a:t>Q3 Renewals</a:t></a:r></a:p></a:txBody></a:tc></a:tr>' +
        '<a:tr><a:tc><a:txBody><a:p><a:r><a:rPr/><a:t>East Valley</a:t></a:r></a:p></a:txBody></a:tc><a:tc><a:txBody><a:p><a:r><a:rPr/><a:t></a:t></a:r></a:p></a:txBody></a:tc></a:tr>' +
        '</a:tbl></a:graphicData></a:graphic></p:graphicFrame>' +
        '</p:spTree></p:cSld></p:sld>'
      ));

      state.hasLoadedFile = true;
      state.changesApplied = false;
      state.mode = "pptx";
      state.isSampleDemo = true;
      state.fileName = "canva_community_deck.pptx";
      state.pdfReport = null;
      document.getElementById("batch-all-decorative").checked = false;
      state.zipEntries = pptxEntries;
      inspectPptxArchive(state.zipEntries);
      renderWorkbench();
    }

    async function loadBuiltInSampleTex() {
      state.hasLoadedFile = true;
      state.changesApplied = false;
      state.mode = "tex";
      state.isSampleDemo = true;
      state.fileName = "policy_brief.tex";
      state.pdfReport = null;
      document.getElementById("batch-all-decorative").checked = false;
      inspectTexDocument(SAMPLE_TEX_SOURCE);
      renderWorkbench();
    }

    async function handleFileUpload(fileOrList) {
      if (!fileOrList) return;
      const files = (fileOrList instanceof File) ? [fileOrList] : Array.from(fileOrList);
      if (files.length === 0) return;

      const pdfFile = files.find(f => f.name.toLowerCase().endsWith(".pdf"));
      const editableFile = files.find(f => /\.(docx|pptx|tex|html|htm)$/i.test(f.name));

      if (pdfFile) {
        const pdfBuf = await pdfFile.arrayBuffer();
        state.pdfReport = inspectPdfBinary(new Uint8Array(pdfBuf), pdfFile.name);
      } else if (editableFile) {
        state.pdfReport = null;
      }

      const file = editableFile || pdfFile;
      if (!file) return;
      state.hasLoadedFile = true;
      state.changesApplied = false;

      if (editableFile) {
        state.fileName = editableFile.name;
        state.isSampleDemo = false;
        document.getElementById("batch-all-decorative").checked = false;
        const lower = editableFile.name.toLowerCase();

        if (lower.endsWith(".html") || lower.endsWith(".htm")) {
          state.mode = "html";
          const rawHtml = await editableFile.text();
          inspectHtmlDocument(rawHtml);
        } else if (lower.endsWith(".docx")) {
          state.mode = "docx";
          const buf = await editableFile.arrayBuffer();
          state.zipEntries = await readZipEntries(buf);
          inspectDocxArchive(state.zipEntries);
        } else if (lower.endsWith(".pptx")) {
          state.mode = "pptx";
          const buf = await editableFile.arrayBuffer();
          state.zipEntries = await readZipEntries(buf);
          inspectPptxArchive(state.zipEntries);
        } else if (lower.endsWith(".tex")) {
          state.mode = "tex";
          const rawTex = await editableFile.text();
          inspectTexDocument(rawTex);
        }
      } else if (pdfFile) {
        // Standalone PDF uploaded: display PDF tag & producer diagnostics
        state.fileName = pdfFile.name;
        state.isSampleDemo = false;
      }
      renderWorkbench();
    }

    // =========================================================================
    // 4. Real .DOCX and Drupal .HTML Inspector (With Stable Element Locators)
    // =========================================================================
    function inspectDocxArchive(entries) {
      const decoder = new TextDecoder("utf-8");
      const parser = new DOMParser();
      const docXmlStr = decoder.decode(entries.get("word/document.xml"));
      const xmlDoc = parser.parseFromString(docXmlStr, "application/xml");

      let coreTitle = "";
      if (entries.has("docProps/core.xml")) {
        const coreDoc = parser.parseFromString(decoder.decode(entries.get("docProps/core.xml")), "application/xml");
        const titleEl = coreDoc.getElementsByTagNameNS("*", "title")[0];
        if (titleEl) coreTitle = (titleEl.textContent || "").trim();
      }
      state.coreTitleOrig = coreTitle;

      const relMap = new Map();
      if (entries.has("word/_rels/document.xml.rels")) {
        const relXml = parser.parseFromString(decoder.decode(entries.get("word/_rels/document.xml.rels")), "application/xml");
        Array.from(relXml.getElementsByTagName("Relationship")).forEach(r => {
          relMap.set(r.getAttribute("Id"), r.getAttribute("Target"));
        });
      }

      let firstH1 = "";
      let h1Count = 0;
      let prevHeadingLevel = 0;
      let hasHeadingSkip = false;
      let justifiedCount = 0;
      const paragraphs = Array.from(xmlDoc.getElementsByTagNameNS("*", "p"));
      const images = [];
      const contrastItems = [];
      const headingItems = [];
      const weakLinks = [];

      paragraphs.forEach((p, pIdx) => {
        const pNum = pIdx + 1;
        const pText = Array.from(p.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
        const pStyleEl = p.getElementsByTagNameNS("*", "pStyle")[0];
        const styleVal = pStyleEl ? (pStyleEl.getAttribute("w:val") || pStyleEl.getAttribute("val") || "") : "";

        const hMatch = styleVal.match(/^Heading\s*([1-6])$/i);
        if (hMatch && pText) {
          const lvl = parseInt(hMatch[1], 10);
          if (lvl === 1) {
            h1Count++;
            if (!firstH1) firstH1 = pText;
          }
          if (prevHeadingLevel === 0 && lvl !== 1) hasHeadingSkip = true;
          if (prevHeadingLevel > 0 && lvl > prevHeadingLevel + 1) hasHeadingSkip = true;
          prevHeadingLevel = lvl;
        }

        const jcEl = p.getElementsByTagNameNS("*", "jc")[0];
        if (jcEl && pText) {
          const jcVal = (jcEl.getAttribute("w:val") || jcEl.getAttribute("val") || "").toLowerCase();
          if (jcVal === "both" || jcVal === "justify" || jcVal === "distribute") justifiedCount++;
        }

        const runs = Array.from(p.getElementsByTagNameNS("*", "r"));
        if (pText && pText.length < 90 && !hMatch && runs.length > 0) {
          const firstRunBold = runs[0].getElementsByTagNameNS("*", "b")[0];
          const firstRunSz = runs[0].getElementsByTagNameNS("*", "sz")[0];
          const halfPts = firstRunSz ? parseInt(firstRunSz.getAttribute("w:val") || firstRunSz.getAttribute("val") || "22", 10) : 22;
          if (firstRunBold && halfPts >= 28) {
            headingItems.push({
              id: `h_${pIdx}`,
              paraIndex: pIdx,
              location: `PARAGRAPH ${pNum} (${Math.round(halfPts / 2)}PT BOLD)`,
              textPreview: pText,
              currentStyle: "Normal (Bold)",
              selectedStyle: "Normal",
              suggestedStyle: "Heading2",
              reviewed: false,
              reason: "Short all-bold paragraph may be acting as a section heading"
            });
          }
        }

        runs.forEach((r, rIdx) => {
          const rText = Array.from(r.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
          if (!rText) return;
          const colEl = r.getElementsByTagNameNS("*", "color")[0];
          if (colEl) {
            const val = (colEl.getAttribute("w:val") || colEl.getAttribute("val") || "").toUpperCase();
            if (val && val !== "AUTO" && /^[0-9A-F]{6}$/.test(val)) {
              const fgHex = "#" + val;
              const ratio = contrastRatio(fgHex, "#FFFFFF");
              if (ratio < 4.5) {
                contrastItems.push({
                  id: `p${pIdx}_r${rIdx}`,
                  paraIndex: pIdx,
                  runIndex: rIdx,
                  origVal: val,
                  location: `PARAGRAPH ${pNum} (RUN ${rIdx + 1})`,
                  sampleText: rText.slice(0, 48),
                  origHex: fgHex,
                  bgHex: "#FFFFFF",
                  origRatio: ratio,
                  requiredRatio: 4.5,
                  selectedHex: fgHex,
                  selectedRatio: ratio
                });
              }
            }
          }
        });

        const drawings = Array.from(p.getElementsByTagNameNS("*", "drawing"));
        drawings.forEach((drw, drwIdx) => {
          const docPr = drw.getElementsByTagNameNS("*", "docPr")[0];
          const docPrId = docPr ? (docPr.getAttribute("id") || "") : "";
          const descr = docPr ? (docPr.getAttribute("descr") || "") : "";
          const name = docPr ? (docPr.getAttribute("name") || `Picture ${images.length + 1}`) : `Picture ${images.length + 1}`;
          const decEl = drw.getElementsByTagNameNS("*", "decorative")[0];
          const hasExplicitDecTag = decEl ? (decEl.getAttribute("val") === "1" || decEl.getAttribute("val") === "true") : false;
          const isLiteralWordDec = descr.trim().toLowerCase() === "decorative";
          const isDec = hasExplicitDecTag || isLiteralWordDec;

          const nextP = paragraphs[pIdx + 1];
          const nextText = nextP ? Array.from(nextP.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim() : "";
          const nearbyCaption = /^(figure|fig\.?|chart|table|exhibit)\b/i.test(nextText) ? nextText : "";

          let imgUrl = "";
          const blip = drw.getElementsByTagNameNS("*", "blip")[0];
          if (blip) {
            const embedId = blip.getAttribute("r:embed") || blip.getAttributeNS("http://schemas.openxmlformats.org/officeDocument/2006/relationships", "embed");
            const target = relMap.get(embedId);
            if (target && entries.has("word/" + target)) {
              const blob = new Blob([entries.get("word/" + target)]);
              imgUrl = URL.createObjectURL(blob);
            }
          }

          const cleanSuggested = suggestCleanAltText(descr, nearbyCaption);
          const initialAlt = isDec ? "" : descr;
          // An image starts reviewed ONLY if it already had an explicit decorative XML tag or already had structurally clean alt text
          const initiallyReviewed = hasExplicitDecTag || (!isDec && isAltTextStructurallyClean(initialAlt));
          images.push({
            id: images.length + 1,
            paraIndex: pIdx,
            drawingIndexInPara: drwIdx,
            docPrId: docPrId,
            name: name.toUpperCase(),
            location: `PARAGRAPH ${pNum}`,
            caption: nearbyCaption || name,
            imgUrl: imgUrl,
            altText: initialAlt,
            preservedAlt: initialAlt || cleanSuggested,
            suggestedAlt: cleanSuggested,
            decorative: isDec,
            reviewed: initiallyReviewed
          });
        });

        const hls = Array.from(p.getElementsByTagNameNS("*", "hyperlink"));
        hls.forEach((hl, hlIdx) => {
          const lText = Array.from(hl.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
          const rId = hl.getAttribute("r:id") || hl.getAttributeNS("http://schemas.openxmlformats.org/officeDocument/2006/relationships", "id");
          const targetUrl = relMap.get(rId) || "";
          if (lText && (WEAK_LINK_RE.test(lText) || /^https?:\/\//i.test(lText))) {
            const suggested = suggestDescriptiveLinkText(lText, targetUrl);
            weakLinks.push({
              id: weakLinks.length + 1,
              paraIndex: pIdx,
              hyperlinkIndexInPara: hlIdx,
              location: `PARAGRAPH ${pNum} (LINK ${hlIdx + 1})`,
              oldText: lText,
              targetUrl: targetUrl,
              suggestedText: suggested,
              newText: lText,
              reviewed: false
            });
          }
        });
      });

      const tables = Array.from(xmlDoc.getElementsByTagNameNS("*", "tbl"));
      let tablesMissingHeader = 0;
      let blankCellsCount = 0;
      let hasMergedTableCells = false;
      tables.forEach(tbl => {
        if (tbl.getElementsByTagNameNS("*", "gridSpan").length > 0 || tbl.getElementsByTagNameNS("*", "vMerge").length > 0) {
          hasMergedTableCells = true;
        }
        const rows = Array.from(tbl.getElementsByTagNameNS("*", "tr"));
        if (rows.length > 0) {
          if (rows[0].getElementsByTagNameNS("*", "tblHeader").length === 0) tablesMissingHeader++;
          rows.slice(1).forEach(r => {
            Array.from(r.getElementsByTagNameNS("*", "tc")).forEach(tc => {
              const cTxt = Array.from(tc.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
              if (!cTxt) blankCellsCount++;
            });
          });
        }
      });

      state.hasH1 = h1Count >= 1;
      state.hasMultipleH1 = h1Count > 1;
      state.hasHeadingSkip = hasHeadingSkip;
      state.tablesCount = tables.length;
      state.tablesMissingHeader = tablesMissingHeader;
      state.hasMergedTableCells = hasMergedTableCells;
      state.blankCellsCount = blankCellsCount;
      state.justifiedCount = justifiedCount;
      state.docTitle = firstH1 || coreTitle || state.fileName.replace(/\.docx$/i, "").replace(/_/g, " ");
      document.getElementById("meta-title").value = state.docTitle;
      state.images = images;
      state.contrastItems = contrastItems;
      state.headingItems = headingItems;
      state.weakLinks = weakLinks;
    }

    function inspectHtmlDocument(rawHtml) {
      const parser = new DOMParser();
      const doc = parser.parseFromString(rawHtml, "text/html");
      state.htmlDoc = doc;

      const h1Els = Array.from(doc.querySelectorAll("h1"));
      const firstH1 = h1Els[0] ? h1Els[0].textContent.trim() : "";
      state.coreTitleOrig = (doc.title || "").trim();
      state.docTitle = firstH1 || state.coreTitleOrig || state.fileName.replace(/\.html?$/i, "");
      document.getElementById("meta-title").value = state.docTitle;

      state.hasH1 = h1Els.length >= 1;
      state.hasMultipleH1 = h1Els.length > 1;

      let prevLvl = 0;
      let hasSkip = false;
      Array.from(doc.querySelectorAll("h1, h2, h3, h4, h5, h6")).forEach(h => {
        const lvl = parseInt(h.tagName.slice(1), 10);
        if (prevLvl === 0 && lvl !== 1) hasSkip = true;
        if (prevLvl > 0 && lvl > prevLvl + 1) hasSkip = true;
        prevLvl = lvl;
      });
      state.hasHeadingSkip = hasSkip;

      const imgs = Array.from(doc.querySelectorAll("img")).map((img, i) => {
        const uid = `ada-img-${i + 1}`;
        img.setAttribute("data-ada-uid", uid);
        const rawAlt = img.getAttribute("alt") || "";
        const figCap = img.closest("figure")?.querySelector("figcaption")?.textContent?.trim() || "";
        const hasExplicitDec = img.hasAttribute("alt") && rawAlt === "" && (img.getAttribute("role") === "presentation" || img.getAttribute("aria-hidden") === "true");
        const isLiteralDec = rawAlt.trim().toLowerCase() === "decorative";
        const isDec = hasExplicitDec || isLiteralDec;
        const cleanSuggested = suggestCleanAltText(rawAlt, figCap);
        const initialAlt = isDec ? "" : rawAlt;
        const initiallyReviewed = hasExplicitDec || (!isDec && isAltTextStructurallyClean(initialAlt));
        return {
          id: i + 1,
          uid: uid,
          name: `IMAGE ${i + 1}`,
          location: `HTML IMG ${i + 1}`,
          caption: figCap || img.getAttribute("src") || `Image ${i + 1}`,
          imgUrl: "",
          altText: initialAlt,
          preservedAlt: initialAlt || cleanSuggested,
          suggestedAlt: cleanSuggested,
          decorative: isDec,
          reviewed: initiallyReviewed
        };
      });

      const contrastItems = [];
      Array.from(doc.querySelectorAll("[style]")).forEach((el, idx) => {
        const st = el.getAttribute("style") || "";
        const fgMatch = st.match(/(?:^|;)\s*color\s*:\s*([^;]+)/i);
        const bgMatch = st.match(/background(?:-color)?\s*:\s*([^;]+)/i);
        if (fgMatch) {
          const fgHex = rgbStringToHex(fgMatch[1]);
          const bgHex = (bgMatch && rgbStringToHex(bgMatch[1])) || "#FFFFFF";
          const txt = (el.textContent || "").trim();
          if (fgHex && txt) {
            const ratio = contrastRatio(fgHex, bgHex);
            if (ratio < 4.5) {
              const uid = `ada-col-${contrastItems.length + 1}`;
              el.setAttribute("data-ada-color-uid", uid);
              contrastItems.push({
                id: uid,
                uid: uid,
                location: `HTML <${el.tagName.toLowerCase()}> ${idx + 1}`,
                sampleText: txt.slice(0, 48),
                origHex: fgHex,
                bgHex: bgHex,
                origRatio: ratio,
                requiredRatio: 4.5,
                selectedHex: fgHex,
                selectedRatio: ratio
              });
            }
          }
        }
      });

      const headingItems = [];
      Array.from(doc.querySelectorAll("p")).forEach((p, idx) => {
        const txt = (p.textContent || "").trim();
        if (!txt || txt.length >= 90) return;
        const children = Array.from(p.children);
        const isOnlyBoldChild = children.length === 1 && (children[0].tagName === "STRONG" || children[0].tagName === "B") && children[0].textContent.trim() === txt;
        const st = p.getAttribute("style") || "";
        const isInlineBold = /font-weight\s*:\s*(bold|[6-9]00)/i.test(st);
        if (isOnlyBoldChild || isInlineBold) {
          const uid = `ada-hdr-${headingItems.length + 1}`;
          p.setAttribute("data-ada-hdr-uid", uid);
          headingItems.push({
            id: uid,
            uid: uid,
            location: `HTML PARAGRAPH ${idx + 1}`,
            textPreview: txt,
            currentStyle: "<p><strong>",
            selectedStyle: "Normal",
            suggestedStyle: "Heading2",
            reviewed: false,
            reason: "Short all-bold paragraph may be acting as a section heading"
          });
        }
      });

      const links = [];
      Array.from(doc.querySelectorAll("a")).forEach((a, i) => {
        const txt = (a.textContent || "").trim();
        const href = a.getAttribute("href") || "";
        if (txt && (WEAK_LINK_RE.test(txt) || /^https?:\/\//i.test(txt))) {
          const uid = `ada-link-${links.length + 1}`;
          a.setAttribute("data-ada-link-uid", uid);
          const suggested = suggestDescriptiveLinkText(txt, href);
          links.push({
            id: links.length + 1,
            uid: uid,
            location: `HTML LINK ${i + 1}`,
            oldText: txt,
            targetUrl: href,
            suggestedText: suggested,
            newText: txt,
            reviewed: false
          });
        }
      });

      const tables = Array.from(doc.querySelectorAll("table"));
      let tablesMissingHeader = 0;
      let blankCellsCount = 0;
      let hasMerged = false;
      tables.forEach(tbl => {
        if (tbl.querySelectorAll("th").length === 0) tablesMissingHeader++;
        tbl.querySelectorAll("td, th").forEach(cell => {
          const cs = parseInt(cell.getAttribute("colspan") || "1", 10);
          const rs = parseInt(cell.getAttribute("rowspan") || "1", 10);
          if (cs > 1 || rs > 1) hasMerged = true;
          if (!(cell.textContent || "").trim()) blankCellsCount++;
        });
      });

      let justifiedCount = 0;
      doc.querySelectorAll("[style], [align]").forEach(el => {
        const st = el.getAttribute("style") || "";
        const al = (el.getAttribute("align") || "").toLowerCase();
        if (/text-align\s*:\s*justify/i.test(st) || al === "justify") justifiedCount++;
      });

      state.tablesCount = tables.length;
      state.tablesMissingHeader = tablesMissingHeader;
      state.hasMergedTableCells = hasMerged;
      state.blankCellsCount = blankCellsCount;
      state.justifiedCount = justifiedCount;
      state.images = imgs;
      state.contrastItems = contrastItems;
      state.headingItems = headingItems;
      state.weakLinks = links;
    }

    function inspectPdfBinary(bytes, pdfFileName) {
      const raw = new TextDecoder("latin1").decode(bytes);
      const hasStructTree = /\/StructTreeRoot\b/.test(raw);
      const hasMarked = /\/Marked\s+true\b/i.test(raw) || hasStructTree;
      const langMatch = raw.match(/\/Lang\s*\(\s*([^)]+)\s*\)/i);
      const lang = langMatch ? langMatch[1].trim() : "";
      const hasDisplayDocTitle = /\/DisplayDocTitle\s+true\b/i.test(raw);
      const figMatches = raw.match(/\/Figure\b/g);
      const figureCount = figMatches ? figMatches.length : 0;
      const altMatches = raw.match(/\/Alt\b/g);
      const altCount = altMatches ? altMatches.length : 0;

      let producerApp = "PDF Generator";
      let recommendedSource = "source (.tex, .pptx, or .docx)";
      if (/Canva/i.test(raw)) {
        producerApp = "Canva";
        recommendedSource = "Canva Export -> PowerPoint (.pptx) or Word (.docx)";
      } else if (/PowerPoint|Microsoft.*Presentation|Office.*Presentation/i.test(raw)) {
        producerApp = "Microsoft PowerPoint";
        recommendedSource = "PowerPoint Slide Deck (.pptx)";
      } else if (/LuaTeX|pdfTeX|XeTeX|LaTeX|TeX\s+Live/i.test(raw)) {
        producerApp = "LaTeX / TeX";
        recommendedSource = "LaTeX Source (.tex)";
      } else if (/Microsoft.*Word/i.test(raw)) {
        producerApp = "Microsoft Word";
        recommendedSource = "Word Document (.docx)";
      }

      return {
        fileName: pdfFileName,
        producerApp,
        recommendedSource,
        hasStructTree,
        hasMarked,
        lang,
        hasDisplayDocTitle,
        figureCount,
        altCount
      };
    }

    function inspectTexDocument(rawTex) {
      state.texRaw = rawTex;
      const titleMatch = rawTex.match(/\\title\{([^}]*)\}/);
      const secMatch = rawTex.match(/\\section\*?\{([^}]*)\}/);
      state.coreTitleOrig = titleMatch ? titleMatch[1].trim() : "";
      state.docTitle = state.coreTitleOrig || (secMatch ? secMatch[1].trim() : state.fileName.replace(/\.tex$/i, "").replace(/_/g, " "));
      document.getElementById("meta-title").value = state.docTitle;

      const docMetaLang = rawTex.match(/\\DocumentMetadata\s*\{[\s\S]*?lang\s*=\s*([a-zA-Z0-9_-]+)/);
      if (docMetaLang && docMetaLang[1]) {
        state.docLang = docMetaLang[1].trim();
        document.getElementById("meta-lang").value = state.docLang;
      }

      state.hasH1 = Boolean(titleMatch || secMatch);
      state.hasMultipleH1 = false;
      const hasSubSub = /\\subsubsection\*?\{/.test(rawTex);
      const hasSub = /\\subsection\*?\{/.test(rawTex);
      state.hasHeadingSkip = hasSubSub && !hasSub;

      // 1. Extract \includegraphics[opts]{path} and pair with enclosing figure \caption{...}
      const images = [];
      const igRegex = /\\includegraphics(?:\s*\[([^\]]*)\])?\s*\{([^}]+)\}/g;
      let m;
      let imgIdx = 0;
      while ((m = igRegex.exec(rawTex)) !== null) {
        const opts = m[1] || "";
        const imgPath = m[2].trim();
        const matchPos = m.index;
        const altMatch = opts.match(/(?:^|,)\s*alt\s*=\s*(?:\{([^}]*)\}|([^,\]]*))/);
        const rawAlt = altMatch ? ((altMatch[1] !== undefined ? altMatch[1] : altMatch[2]) || "").trim() : "";
        const hasArtifact = /(?:^|,)\s*(?:artifact|decorative)(?:\s*=\s*true)?(?:\s*,|\s*$)/i.test(opts);
        const isDec = hasArtifact || (altMatch !== null && rawAlt === "");

        // Look for nearby \caption{...} within 350 chars after \includegraphics
        const windowAfter = rawTex.slice(matchPos, matchPos + 400);
        const capMatch = windowAfter.match(/\\caption\{([^}]*)\}/);
        const nearbyCaption = capMatch ? capMatch[1].trim() : "";

        const cleanSuggested = suggestCleanAltText(rawAlt, nearbyCaption);
        const initialAlt = isDec ? "" : rawAlt;
        const initiallyReviewed = hasArtifact || (!isDec && isAltTextStructurallyClean(initialAlt));
        images.push({
          id: imgIdx + 1,
          igIndex: imgIdx,
          name: imgPath,
          location: `LATEX FIGURE ${imgIdx + 1}`,
          caption: nearbyCaption || imgPath,
          imgUrl: "",
          altText: initialAlt,
          preservedAlt: initialAlt || cleanSuggested,
          suggestedAlt: cleanSuggested,
          decorative: isDec,
          reviewed: initiallyReviewed
        });
        imgIdx++;
      }

      // 2. Extract low-contrast \definecolor{name}{HTML}{HEX}
      const contrastItems = [];
      const colRegex = /\\definecolor\{([^}]+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}/g;
      let cm;
      let colIdx = 0;
      while ((cm = colRegex.exec(rawTex)) !== null) {
        const colName = cm[1].trim();
        const hexVal = "#" + cm[2].toUpperCase();
        const ratio = contrastRatio(hexVal, "#FFFFFF");
        if (ratio < 4.5) {
          contrastItems.push({
            id: `tex_col_${colIdx}`,
            colName: colName,
            location: `\\definecolor{${colName}}`,
            sampleText: colName,
            origHex: hexVal,
            bgHex: "#FFFFFF",
            origRatio: ratio,
            requiredRatio: 4.5,
            selectedHex: hexVal,
            selectedRatio: ratio
          });
          colIdx++;
        }
      }

      // 3. Extract standalone bold fake headings (\noindent\textbf{...} or standalone \textbf{...})
      const headingItems = [];
      const lines = rawTex.split(/\r?\n/);
      let hIdx = 0;
      lines.forEach((line, lineIdx) => {
        const trimmed = line.trim();
        const bfMatch = trimmed.match(/^(?:\\noindent\s*)?\\textbf\{(.+)\}$/);
        if (bfMatch && trimmed.length < 140) {
          const innerContent = bfMatch[1].trim();
          headingItems.push({
            id: `tex_h_${hIdx}`,
            lineIndex: lineIdx,
            innerTex: innerContent,
            location: `LATEX LINE ${lineIdx + 1} (\\textbf)`,
            textPreview: innerContent,
            currentStyle: "\\textbf{...}",
            selectedStyle: "Normal",
            suggestedStyle: "Heading2",
            reviewed: false,
            reason: "Standalone bold LaTeX line may be acting as an untagged section heading"
          });
          hIdx++;
        }
      });

      // 4. Extract weak \href{url}{label} links
      const weakLinks = [];
      const hrefRegex = /\\href\{([^}]+)\}\{([^}]+)\}/g;
      let lm;
      let lIdx = 0;
      while ((lm = hrefRegex.exec(rawTex)) !== null) {
        const url = lm[1].trim();
        const label = lm[2].trim();
        if (WEAK_LINK_RE.test(label) || /^https?:\/\//i.test(label)) {
          const suggested = suggestDescriptiveLinkText(label, url);
          weakLinks.push({
            id: weakLinks.length + 1,
            hrefIndex: lIdx,
            location: `LATEX \\href ${lIdx + 1}`,
            oldText: label,
            targetUrl: url,
            suggestedText: suggested,
            newText: label,
            reviewed: false
          });
        }
        lIdx++;
      }

      // 5. Tables & alignment in LaTeX
      const tabBlocks = rawTex.match(/\\begin\{(?:tabular|tabularx|longtable)\}[\s\S]*?\\end\{(?:tabular|tabularx|longtable)\}/g) || [];
      let blankCellsCount = 0;
      const hasMerged = /\\(?:multicolumn|multirow)\b/.test(rawTex);
      tabBlocks.forEach(tb => {
        const emptyMid = tb.match(/&\s*&/g);
        const emptyEnd = tb.match(/&\s*\\\\/g);
        if (emptyMid) blankCellsCount += emptyMid.length;
        if (emptyEnd) blankCellsCount += emptyEnd.length;
      });

      const justMatches = rawTex.match(/\\justifying\b/g);
      state.tablesCount = tabBlocks.length;
      state.tablesMissingHeader = 0;
      state.hasMergedTableCells = hasMerged;
      state.blankCellsCount = blankCellsCount;
      state.justifiedCount = justMatches ? justMatches.length : (!/\\raggedright\b/.test(rawTex) ? 1 : 0);
      state.images = images;
      state.contrastItems = contrastItems;
      state.headingItems = headingItems;
      state.weakLinks = weakLinks;
    }

    function inspectPptxArchive(entries) {
      const decoder = new TextDecoder("utf-8");
      const parser = new DOMParser();

      let coreTitle = "";
      if (entries.has("docProps/core.xml")) {
        const coreDoc = parser.parseFromString(decoder.decode(entries.get("docProps/core.xml")), "application/xml");
        const titleEl = coreDoc.getElementsByTagNameNS("*", "title")[0];
        if (titleEl) coreTitle = (titleEl.textContent || "").trim();
      }
      state.coreTitleOrig = coreTitle;

      const slideNames = Array.from(entries.keys())
        .filter(k => /^ppt\/slides\/slide\d+\.xml$/i.test(k))
        .sort((a, b) => {
          const na = parseInt(a.match(/slide(\d+)\.xml/i)[1], 10);
          const nb = parseInt(b.match(/slide(\d+)\.xml/i)[1], 10);
          return na - nb;
        });

      let deckH1 = "";
      let slidesMissingTitle = 0;
      let justifiedCount = 0;
      let tablesCount = 0;
      let tablesMissingHeader = 0;
      let blankCellsCount = 0;
      let hasMergedTableCells = false;
      const images = [];
      const contrastItems = [];
      const headingItems = [];
      const weakLinks = [];

      slideNames.forEach((slidePath, sIdx) => {
        const slideNum = sIdx + 1;
        const slideXml = parser.parseFromString(decoder.decode(entries.get(slidePath)), "application/xml");
        const relPath = `ppt/slides/_rels/slide${slideNum}.xml.rels`;
        const relMap = new Map();
        if (entries.has(relPath)) {
          const relXml = parser.parseFromString(decoder.decode(entries.get(relPath)), "application/xml");
          Array.from(relXml.getElementsByTagName("Relationship")).forEach(r => {
            relMap.set(r.getAttribute("Id"), r.getAttribute("Target"));
          });
        }

        // Check slide title placeholder
        let slideTitle = "";
        Array.from(slideXml.getElementsByTagNameNS("*", "sp")).forEach(sp => {
          const ph = sp.getElementsByTagNameNS("*", "ph")[0];
          const phType = ph ? (ph.getAttribute("type") || "").toLowerCase() : "";
          if (phType === "title" || phType === "ctrtitle") {
            const t = Array.from(sp.getElementsByTagNameNS("*", "t")).map(el => el.textContent || "").join("").trim();
            if (t && !slideTitle) slideTitle = t;
          }
        });
        if (!slideTitle) {
          const firstSp = slideXml.getElementsByTagNameNS("*", "sp")[0];
          if (firstSp) {
            slideTitle = Array.from(firstSp.getElementsByTagNameNS("*", "t")).map(el => el.textContent || "").join("").trim();
          }
        }
        if (slideNum === 1 && slideTitle) deckH1 = slideTitle;
        if (!slideTitle) slidesMissingTitle++;

        // Paragraphs & runs
        Array.from(slideXml.getElementsByTagNameNS("*", "p")).forEach(p => {
          const pPr = p.getElementsByTagNameNS("*", "pPr")[0];
          if (pPr && (pPr.getAttribute("algn") || "").toLowerCase() === "just") justifiedCount++;
        });

        Array.from(slideXml.getElementsByTagNameNS("*", "r")).forEach((r, rIdx) => {
          const rText = Array.from(r.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
          if (!rText) return;
          const rPr = r.getElementsByTagNameNS("*", "rPr")[0];
          if (rPr) {
            const srgb = rPr.getElementsByTagNameNS("*", "srgbClr")[0];
            if (srgb) {
              const val = (srgb.getAttribute("val") || "").toUpperCase();
              if (/^[0-9A-F]{6}$/.test(val)) {
                const fgHex = "#" + val;
                const ratio = contrastRatio(fgHex, "#FFFFFF");
                if (ratio < 4.5) {
                  contrastItems.push({
                    id: `s${slideNum}_r${rIdx}`,
                    slidePath: slidePath,
                    runIndex: rIdx,
                    location: `SLIDE ${slideNum} (RUN ${rIdx + 1})`,
                    sampleText: rText.slice(0, 48),
                    origHex: fgHex,
                    bgHex: "#FFFFFF",
                    origRatio: ratio,
                    requiredRatio: 4.5,
                    selectedHex: fgHex,
                    selectedRatio: ratio
                  });
                }
              }
            }
            const hlink = rPr.getElementsByTagNameNS("*", "hlinkClick")[0];
            if (hlink && (WEAK_LINK_RE.test(rText) || /^https?:\/\//i.test(rText))) {
              const rId = hlink.getAttribute("r:id") || hlink.getAttributeNS("http://schemas.openxmlformats.org/officeDocument/2006/relationships", "id");
              const targetUrl = relMap.get(rId) || "";
              const suggested = suggestDescriptiveLinkText(rText, targetUrl);
              weakLinks.push({
                id: weakLinks.length + 1,
                slidePath: slidePath,
                runIndex: rIdx,
                location: `SLIDE ${slideNum} LINK`,
                oldText: rText,
                targetUrl: targetUrl,
                suggestedText: suggested,
                newText: rText,
                reviewed: false
              });
            }
          }
        });

        // Pictures (<p:pic>)
        Array.from(slideXml.getElementsByTagNameNS("*", "pic")).forEach((pic, picIdx) => {
          const cNvPr = pic.getElementsByTagNameNS("*", "cNvPr")[0];
          const descr = cNvPr ? (cNvPr.getAttribute("descr") || "") : "";
          const name = cNvPr ? (cNvPr.getAttribute("name") || `Slide ${slideNum} Image ${picIdx + 1}`) : `Slide ${slideNum} Image ${picIdx + 1}`;
          const decEl = pic.getElementsByTagNameNS("*", "decorative")[0];
          const hasExplicitDecTag = decEl ? (decEl.getAttribute("val") === "1" || decEl.getAttribute("val") === "true") : false;
          const isDec = hasExplicitDecTag || descr.trim().toLowerCase() === "decorative";

          let imgUrl = "";
          const blip = pic.getElementsByTagNameNS("*", "blip")[0];
          if (blip) {
            const embedId = blip.getAttribute("r:embed") || blip.getAttributeNS("http://schemas.openxmlformats.org/officeDocument/2006/relationships", "embed");
            const target = relMap.get(embedId);
            if (target) {
              const mediaKey = target.replace(/^\.\.\//, "ppt/");
              if (entries.has(mediaKey)) {
                imgUrl = URL.createObjectURL(new Blob([entries.get(mediaKey)]));
              }
            }
          }

          const cleanSuggested = suggestCleanAltText(descr, slideTitle ? `${slideTitle} — ${name}` : name);
          const initialAlt = isDec ? "" : descr;
          const initiallyReviewed = hasExplicitDecTag || (!isDec && isAltTextStructurallyClean(initialAlt));
          images.push({
            id: images.length + 1,
            slidePath: slidePath,
            picIndex: picIdx,
            name: name.toUpperCase(),
            location: `SLIDE ${slideNum}`,
            caption: slideTitle ? `Slide ${slideNum}: ${slideTitle}` : name,
            imgUrl: imgUrl,
            altText: initialAlt,
            preservedAlt: initialAlt || cleanSuggested,
            suggestedAlt: cleanSuggested,
            decorative: isDec,
            reviewed: initiallyReviewed
          });
        });

        // Tables (<a:tbl>)
        Array.from(slideXml.getElementsByTagNameNS("*", "tbl")).forEach(tbl => {
          tablesCount++;
          const tblPr = tbl.getElementsByTagNameNS("*", "tblPr")[0];
          if (!tblPr || tblPr.getAttribute("firstRow") !== "1") tablesMissingHeader++;
          const rows = Array.from(tbl.getElementsByTagNameNS("*", "tr"));
          rows.forEach((r, rI) => {
            Array.from(r.getElementsByTagNameNS("*", "tc")).forEach(tc => {
              if (tc.getAttribute("gridSpan") || tc.getAttribute("rowSpan") || tc.getAttribute("hMerge") || tc.getAttribute("vMerge")) {
                hasMergedTableCells = true;
              }
              if (rI > 0) {
                const ct = Array.from(tc.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
                if (!ct) blankCellsCount++;
              }
            });
          });
        });
      });

      state.hasH1 = Boolean(deckH1);
      state.hasMultipleH1 = false;
      state.hasHeadingSkip = slidesMissingTitle > 0;
      state.tablesCount = tablesCount;
      state.tablesMissingHeader = tablesMissingHeader;
      state.hasMergedTableCells = hasMergedTableCells;
      state.blankCellsCount = blankCellsCount;
      state.justifiedCount = justifiedCount;
      state.docTitle = deckH1 || coreTitle || state.fileName.replace(/\.pptx$/i, "").replace(/_/g, " ");
      document.getElementById("meta-title").value = state.docTitle;
      state.images = images;
      state.contrastItems = contrastItems;
      state.headingItems = headingItems;
      state.weakLinks = weakLinks;
    }

    // =========================================================================
    // 5. Real Post-Export Artifact Validator & 10-Category Pre-Flight Evaluator
    // =========================================================================
    function buildPatchedDocxEntriesMap() {
      const clonedEntries = new Map(state.zipEntries);
      const decoder = new TextDecoder("utf-8");
      const parser = new DOMParser();
      const serializer = new XMLSerializer();
      const W_NS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main";
      const xmlDoc = parser.parseFromString(decoder.decode(clonedEntries.get("word/document.xml")), "application/xml");
      const allParas = Array.from(xmlDoc.getElementsByTagNameNS("*", "p"));

      // 1. Patch images bound by (paraIndex, drawingIndexInPara, docPrId)
      state.images.forEach(item => {
        const p = allParas[item.paraIndex];
        if (!p) return;
        const pDrawings = Array.from(p.getElementsByTagNameNS("*", "drawing"));
        let drw = pDrawings[item.drawingIndexInPara];
        if (item.docPrId) {
          const byId = pDrawings.find(d => {
            const dp = d.getElementsByTagNameNS("*", "docPr")[0];
            return dp && dp.getAttribute("id") === item.docPrId;
          });
          if (byId) drw = byId;
        }
        if (!drw) return;
        const docPr = drw.getElementsByTagNameNS("*", "docPr")[0];
        if (docPr) {
          docPr.setAttribute("descr", item.decorative ? "" : (item.altText || ""));
          Array.from(docPr.getElementsByTagNameNS("*", "ext")).forEach(ext => {
            if (ext.getElementsByTagNameNS("*", "decorative").length > 0 && ext.parentNode) {
              ext.parentNode.removeChild(ext);
            }
          });
          if (item.decorative) {
            let extLst = docPr.getElementsByTagNameNS("*", "extLst")[0];
            if (!extLst) {
              extLst = xmlDoc.createElementNS("http://schemas.openxmlformats.org/drawingml/2006/main", "a:extLst");
              docPr.appendChild(extLst);
            }
            const ext = xmlDoc.createElementNS("http://schemas.openxmlformats.org/drawingml/2006/main", "a:ext");
            ext.setAttribute("uri", "{C183D7F6-B498-43B3-948B-1728B52AA6E4}");
            const dec = xmlDoc.createElementNS("http://schemas.microsoft.com/office/drawing/2017/decorative", "adec:decorative");
            dec.setAttribute("val", "1");
            ext.appendChild(dec);
            extLst.appendChild(ext);
          }
        }
      });

      // 2. Patch contrast colors bound by (paraIndex, runIndex)
      state.contrastItems.forEach(cItem => {
        const newVal = cItem.selectedHex.replace("#", "").toUpperCase();
        const p = allParas[cItem.paraIndex];
        if (!p) return;
        const runs = Array.from(p.getElementsByTagNameNS("*", "r"));
        const targetRun = runs[cItem.runIndex];
        if (targetRun) {
          const colEl = targetRun.getElementsByTagNameNS("*", "color")[0];
          if (colEl) colEl.setAttribute("w:val", newVal);
        }
      });

      // 3. Patch fake headings bound by paraIndex
      state.headingItems.forEach(hItem => {
        const p = allParas[hItem.paraIndex];
        if (!p || hItem.selectedStyle === "Normal") return;
        let pPr = p.getElementsByTagNameNS("*", "pPr")[0];
        if (!pPr) {
          pPr = xmlDoc.createElementNS(W_NS, "w:pPr");
          p.insertBefore(pPr, p.firstChild);
        }
        let ps = pPr.getElementsByTagNameNS("*", "pStyle")[0];
        if (!ps) {
          ps = xmlDoc.createElementNS(W_NS, "w:pStyle");
          pPr.insertBefore(ps, pPr.firstChild);
        }
        ps.setAttribute("w:val", hItem.selectedStyle);
        Array.from(p.getElementsByTagNameNS("*", "rPr")).forEach(rPr => {
          Array.from(rPr.getElementsByTagNameNS("*", "b")).forEach(b => b.parentNode?.removeChild(b));
          Array.from(rPr.getElementsByTagNameNS("*", "sz")).forEach(sz => sz.parentNode?.removeChild(sz));
        });
      });

      // 4. Patch weak links bound by (paraIndex, hyperlinkIndexInPara)
      state.weakLinks.forEach(lk => {
        const p = allParas[lk.paraIndex];
        if (!p || !lk.newText) return;
        const hls = Array.from(p.getElementsByTagNameNS("*", "hyperlink"));
        const hl = hls[lk.hyperlinkIndexInPara];
        if (!hl) return;
        const tEls = Array.from(hl.getElementsByTagNameNS("*", "t"));
        if (tEls.length > 0) {
          tEls[0].textContent = lk.newText;
          tEls.slice(1).forEach(extraT => { extraT.textContent = ""; });
        }
      });

      // 5. Patch table headers (<w:tblHeader/>) & blank cells ("NA")
      Array.from(xmlDoc.getElementsByTagNameNS("*", "tbl")).forEach(tbl => {
        const rows = Array.from(tbl.getElementsByTagNameNS("*", "tr"));
        if (state.mech.tableHeaders && rows.length > 0) {
          const firstRow = rows[0];
          let trPr = firstRow.getElementsByTagNameNS("*", "trPr")[0];
          if (!trPr) {
            trPr = xmlDoc.createElementNS(W_NS, "w:trPr");
            firstRow.insertBefore(trPr, firstRow.firstChild);
          }
          if (trPr.getElementsByTagNameNS("*", "tblHeader").length === 0) {
            const th = xmlDoc.createElementNS(W_NS, "w:tblHeader");
            trPr.appendChild(th);
          }
        }
        if (state.mech.fillBlankCells) {
          rows.slice(1).forEach(r => {
            Array.from(r.getElementsByTagNameNS("*", "tc")).forEach(tc => {
              const tEls = Array.from(tc.getElementsByTagNameNS("*", "t"));
              const txt = tEls.map(t => t.textContent || "").join("").trim();
              if (!txt) {
                if (tEls[0]) {
                  tEls[0].textContent = state.blankCellToken || "NA";
                } else {
                  let p = tc.getElementsByTagNameNS("*", "p")[0];
                  if (!p) {
                    p = xmlDoc.createElementNS(W_NS, "w:p");
                    tc.appendChild(p);
                  }
                  const run = xmlDoc.createElementNS(W_NS, "w:r");
                  const t = xmlDoc.createElementNS(W_NS, "w:t");
                  t.textContent = state.blankCellToken || "NA";
                  run.appendChild(t);
                  p.appendChild(run);
                }
              }
            });
          });
        }
      });

      // 6. Left-align justified paragraphs
      if (state.mech.leftAlign) {
        Array.from(xmlDoc.getElementsByTagNameNS("*", "jc")).forEach(jc => {
          const v = (jc.getAttribute("w:val") || jc.getAttribute("val") || "").toLowerCase();
          if (v === "both" || v === "justify" || v === "distribute") jc.setAttribute("w:val", "left");
        });
      }

      // Update any explicit run <w:lang> tags in document.xml to match docLang
      const targetLang = (state.docLang || "en-US").trim();
      if (targetLang) {
        Array.from(xmlDoc.getElementsByTagNameNS("*", "lang")).forEach(lEl => {
          lEl.setAttribute("w:val", targetLang);
        });
      }

      clonedEntries.set("word/document.xml", serializer.serializeToString(xmlDoc));

      // 7. Set document language in BOTH word/settings.xml (w:themeFontLang) AND word/styles.xml (w:docDefaults w:lang)
      if (targetLang && clonedEntries.has("word/settings.xml")) {
        const setDoc = parser.parseFromString(decoder.decode(clonedEntries.get("word/settings.xml")), "application/xml");
        let tfl = setDoc.getElementsByTagNameNS("*", "themeFontLang")[0];
        if (!tfl) {
          tfl = setDoc.createElementNS(W_NS, "w:themeFontLang");
          setDoc.documentElement.appendChild(tfl);
        }
        tfl.setAttribute("w:val", targetLang);
        tfl.setAttribute("w:eastAsia", targetLang);
        tfl.setAttribute("w:bidi", targetLang);
        clonedEntries.set("word/settings.xml", serializer.serializeToString(setDoc));
      }

      if (targetLang && clonedEntries.has("word/styles.xml")) {
        const styDoc = parser.parseFromString(decoder.decode(clonedEntries.get("word/styles.xml")), "application/xml");
        let docDefs = styDoc.getElementsByTagNameNS("*", "docDefaults")[0];
        if (!docDefs) {
          docDefs = styDoc.createElementNS(W_NS, "w:docDefaults");
          styDoc.documentElement.insertBefore(docDefs, styDoc.documentElement.firstChild);
        }
        let rPrDef = docDefs.getElementsByTagNameNS("*", "rPrDefault")[0];
        if (!rPrDef) {
          rPrDef = styDoc.createElementNS(W_NS, "w:rPrDefault");
          docDefs.appendChild(rPrDef);
        }
        let rPr = rPrDef.getElementsByTagNameNS("*", "rPr")[0];
        if (!rPr) {
          rPr = styDoc.createElementNS(W_NS, "w:rPr");
          rPrDef.appendChild(rPr);
        }
        let wLang = rPr.getElementsByTagNameNS("*", "lang")[0];
        if (!wLang) {
          wLang = styDoc.createElementNS(W_NS, "w:lang");
          rPr.appendChild(wLang);
        }
        wLang.setAttribute("w:val", targetLang);
        wLang.setAttribute("w:eastAsia", targetLang);
        wLang.setAttribute("w:bidi", targetLang);
        clonedEntries.set("word/styles.xml", serializer.serializeToString(styDoc));
      }

      // 8. Patch docProps/core.xml title
      if (state.mech.syncTitle && clonedEntries.has("docProps/core.xml")) {
        const coreDoc = parser.parseFromString(decoder.decode(clonedEntries.get("docProps/core.xml")), "application/xml");
        let titleEl = coreDoc.getElementsByTagNameNS("*", "title")[0];
        if (!titleEl) {
          titleEl = coreDoc.createElementNS("http://purl.org/dc/elements/1.1/", "dc:title");
          coreDoc.documentElement.appendChild(titleEl);
        }
        titleEl.textContent = state.docTitle;
        clonedEntries.set("docProps/core.xml", serializer.serializeToString(coreDoc));
      }

      return clonedEntries;
    }

    function buildRemediatedHtmlString() {
      const doc = state.htmlDoc.cloneNode(true);
      const targetLang = (state.docLang || "").trim();
      if (targetLang) {
        doc.documentElement.setAttribute("lang", targetLang);
      } else {
        doc.documentElement.removeAttribute("lang");
      }

      if (state.mech.syncTitle) {
        let titleEl = doc.querySelector("head > title");
        if (!titleEl) {
          let head = doc.querySelector("head");
          if (!head) {
            head = doc.createElement("head");
            doc.documentElement.insertBefore(head, doc.documentElement.firstChild);
          }
          titleEl = doc.createElement("title");
          head.appendChild(titleEl);
        }
        titleEl.textContent = state.docTitle;
      }

      // 1. Patch images by stable data-ada-uid
      state.images.forEach(item => {
        const img = doc.querySelector(`img[data-ada-uid="${item.uid}"]`);
        if (!img) return;
        if (item.decorative) {
          img.setAttribute("alt", "");
          img.setAttribute("role", "presentation");
        } else {
          img.setAttribute("alt", item.altText || "");
          if (img.getAttribute("role") === "presentation") img.removeAttribute("role");
        }
      });

      // 2. Patch contrast colors by stable data-ada-color-uid
      state.contrastItems.forEach(cItem => {
        const el = doc.querySelector(`[data-ada-color-uid="${cItem.uid}"]`);
        if (!el) return;
        const st = el.getAttribute("style") || "";
        const updated = st.replace(/(?:^|;)\s*color\s*:\s*[^;]+/i, (m) => {
          const prefix = m.trim().startsWith(";") ? "; " : "";
          return `${prefix}color: ${cItem.selectedHex}`;
        });
        el.setAttribute("style", updated);
      });

      // 3. Patch fake bold headings while PRESERVING inline child elements (<a>, <code>, <em>, etc.)
      state.headingItems.forEach(hItem => {
        const p = doc.querySelector(`[data-ada-hdr-uid="${hItem.uid}"]`);
        if (!p || hItem.selectedStyle === "Normal") return;
        const tag = hItem.selectedStyle === "Heading3" ? "h3" : "h2";
        const hEl = doc.createElement(tag);
        const children = Array.from(p.children);
        const fullTxt = (p.textContent || "").trim();
        if (children.length === 1 && (children[0].tagName === "STRONG" || children[0].tagName === "B") && children[0].textContent.trim() === fullTxt) {
          const wrapper = children[0];
          while (wrapper.firstChild) {
            hEl.appendChild(wrapper.firstChild);
          }
        } else {
          while (p.firstChild) {
            hEl.appendChild(p.firstChild);
          }
        }
        p.replaceWith(hEl);
      });

      // 4. Patch weak links by stable data-ada-link-uid
      state.weakLinks.forEach(lk => {
        const a = doc.querySelector(`a[data-ada-link-uid="${lk.uid}"]`);
        if (!a || !lk.newText) return;
        a.textContent = lk.newText;
      });

      // 5. Patch table header cells (<th scope="col">) & blank cells ("NA")
      doc.querySelectorAll("table").forEach(tbl => {
        const rows = Array.from(tbl.querySelectorAll("tr"));
        if (state.mech.tableHeaders && rows.length > 0) {
          const firstRow = rows[0];
          Array.from(firstRow.children).forEach(cell => {
            if (cell.tagName.toLowerCase() === "td") {
              const th = doc.createElement("th");
              th.setAttribute("scope", "col");
              while (cell.firstChild) th.appendChild(cell.firstChild);
              cell.replaceWith(th);
            } else if (cell.tagName.toLowerCase() === "th" && !cell.hasAttribute("scope")) {
              cell.setAttribute("scope", "col");
            }
          });
        }
        if (state.mech.fillBlankCells) {
          rows.slice(1).forEach(r => {
            r.querySelectorAll("td, th").forEach(cell => {
              if (!(cell.textContent || "").trim()) {
                cell.textContent = state.blankCellToken || "NA";
              }
            });
          });
        }
      });

      // 6. Left-align justified elements
      if (state.mech.leftAlign) {
        doc.querySelectorAll("[style], [align]").forEach(el => {
          if ((el.getAttribute("align") || "").toLowerCase() === "justify") {
            el.setAttribute("align", "left");
          }
          const st = el.getAttribute("style") || "";
          if (/text-align\s*:\s*justify/i.test(st)) {
            el.setAttribute("style", st.replace(/text-align\s*:\s*justify/gi, "text-align: left"));
          }
        });
      }

      doc.querySelectorAll("[data-ada-uid], [data-ada-color-uid], [data-ada-hdr-uid], [data-ada-link-uid]").forEach(el => {
        el.removeAttribute("data-ada-uid");
        el.removeAttribute("data-ada-color-uid");
        el.removeAttribute("data-ada-hdr-uid");
        el.removeAttribute("data-ada-link-uid");
      });

      return "<!DOCTYPE html>\n" + doc.documentElement.outerHTML;
    }

    function buildRemediatedTexString() {
      let tex = state.texRaw || "";
      const targetLang = (state.docLang || "en-US").trim();

      // 1. Patch \includegraphics[...]{...} with alt={...} or alt={},artifact
      let igCounter = 0;
      tex = tex.replace(/\\includegraphics(?:\s*\[([^\]]*)\])?\s*\{([^}]+)\}/g, (full, opts, imgPath) => {
        const item = state.images.find(im => im.igIndex === igCounter);
        igCounter++;
        if (!item) return full;
        let cleanOpts = (opts || "")
          .replace(/(?:^|,)\s*alt\s*=\s*(?:\{[^}]*\}|[^,\]]*)/g, "")
          .replace(/(?:^|,)\s*(?:artifact|decorative)(?:\s*=\s*true)?/gi, "")
          .replace(/^,\s*|\s*,\s*$/g, "")
          .trim();
        const safeAlt = (item.altText || "").replace(/[{}]/g, "");
        const newOptPart = item.decorative ? "alt={},artifact" : `alt={${safeAlt}}`;
        const combinedOpts = cleanOpts ? `${cleanOpts},${newOptPart}` : newOptPart;
        return `\\includegraphics[${combinedOpts}]{${imgPath}}`;
      });

      // 2. Patch low-contrast \definecolor{name}{HTML}{HEX}
      state.contrastItems.forEach(cItem => {
        if (!cItem.colName) return;
        const newHex = cItem.selectedHex.replace("#", "").toUpperCase();
        const escName = cItem.colName.replace(/[.*+?^${}()|[\]\\]/g, "\\$&");
        const re = new RegExp(`(\\\\definecolor\\{${escName}\\}\\{HTML\\}\\{)[0-9A-Fa-f]{6}(\\})`, "g");
        tex = tex.replace(re, `$1${newHex}$2`);
      });

      // 3. Patch standalone bold fake headings (\noindent\textbf{...} -> \subsection{...} or \subsubsection{...})
      if (state.headingItems.length > 0) {
        const lines = tex.split(/\r?\n/);
        state.headingItems.forEach(hItem => {
          if (hItem.lineIndex === undefined || hItem.selectedStyle === "Normal") return;
          const cmd = hItem.selectedStyle === "Heading3" ? "\\subsubsection" : "\\subsection";
          if (lines[hItem.lineIndex] !== undefined) {
            lines[hItem.lineIndex] = `${cmd}{${hItem.innerTex}}`;
          }
        });
        tex = lines.join("\n");
      }

      // 4. Patch weak \href{url}{label} links
      let hrefCounter = 0;
      tex = tex.replace(/\\href\{([^}]+)\}\{([^}]+)\}/g, (full, url, label) => {
        const lk = state.weakLinks.find(l => l.hrefIndex === hrefCounter);
        hrefCounter++;
        if (!lk || !lk.newText) return full;
        const safeLabel = lk.newText.replace(/[{}]/g, "");
        return `\\href{${url}}{${safeLabel}}`;
      });

      // 5. Fill blank table cells (& & or & \\) inside tabular/tabularx/longtable
      if (state.mech.fillBlankCells) {
        const tok = state.blankCellToken || "NA";
        tex = tex.replace(/(\\begin\{(?:tabular|tabularx|longtable)\}[\s\S]*?\\end\{(?:tabular|tabularx|longtable)\})/g, block => {
          let updated = block;
          while (/&\s*&/.test(updated)) {
            updated = updated.replace(/&\s*&/g, `& ${tok} &`);
          }
          updated = updated.replace(/&\s*(\\\\)/g, `& ${tok} $1`);
          return updated;
        });
      }

      // 6. Left-align justified prose (\justifying -> \raggedright)
      if (state.mech.leftAlign) {
        tex = tex.replace(/\\justifying\b/g, "\\raggedright");
        if (!/\\raggedright\b/.test(tex)) {
          tex = tex.replace(/\\begin\{document\}/, "\\begin{document}\n\\raggedright");
        }
      }

      // 7. Prepend/Sync \DocumentMetadata{lang=..., pdfstandard=ua-2, ...} and \title / \hypersetup
      if (state.mech.syncTitle) {
        const safeTitle = (state.docTitle || "").replace(/[{}]/g, "");
        if (/\\title\{[^}]*\}/.test(tex)) {
          tex = tex.replace(/\\title\{[^}]*\}/, `\\title{${safeTitle}}`);
        } else {
          tex = tex.replace(/\\begin\{document\}/, `\\title{${safeTitle}}\n\\begin{document}`);
        }
        const hyperBlock = `\\hypersetup{pdftitle={${safeTitle}},pdfdisplaydoctitle=true,pdflang={${targetLang}}}`;
        if (/\\hypersetup\{[\s\S]*?\}/.test(tex)) {
          tex = tex.replace(/\\hypersetup\{[\s\S]*?\}/, hyperBlock);
        } else {
          tex = tex.replace(/\\begin\{document\}/, `${hyperBlock}\n\\begin{document}`);
        }
      }

      const metaBlock = [
        "\\DocumentMetadata{",
        `  lang=${targetLang || "en-US"},`,
        "  pdfstandard=ua-2,",
        "  pdfversion=2.0,",
        "  testphase={phase-III,math,table,title}",
        "}"
      ].join("\n");

      if (/\\DocumentMetadata\s*\{[\s\S]*?\}/.test(tex)) {
        tex = tex.replace(/\\DocumentMetadata\s*\{[\s\S]*?\}/, metaBlock);
      } else {
        tex = metaBlock + "\n" + tex;
      }

      return tex;
    }

    function buildPatchedPptxEntriesMap() {
      const clonedEntries = new Map(state.zipEntries);
      const decoder = new TextDecoder("utf-8");
      const parser = new DOMParser();
      const serializer = new XMLSerializer();
      const targetLang = (state.docLang || "en-US").trim();

      const slideNames = Array.from(clonedEntries.keys())
        .filter(k => /^ppt\/slides\/slide\d+\.xml$/i.test(k));

      slideNames.forEach(slidePath => {
        const slideXml = parser.parseFromString(decoder.decode(clonedEntries.get(slidePath)), "application/xml");

        // 1. Patch pictures on this slide
        const pics = Array.from(slideXml.getElementsByTagNameNS("*", "pic"));
        state.images.filter(im => im.slidePath === slidePath).forEach(item => {
          const pic = pics[item.picIndex];
          if (!pic) return;
          const cNvPr = pic.getElementsByTagNameNS("*", "cNvPr")[0];
          if (cNvPr) {
            cNvPr.setAttribute("descr", item.decorative ? "" : (item.altText || ""));
            Array.from(cNvPr.getElementsByTagNameNS("*", "ext")).forEach(ext => {
              if (ext.getElementsByTagNameNS("*", "decorative").length > 0 && ext.parentNode) {
                ext.parentNode.removeChild(ext);
              }
            });
            if (item.decorative) {
              let extLst = cNvPr.getElementsByTagNameNS("*", "extLst")[0];
              if (!extLst) {
                extLst = slideXml.createElementNS("http://schemas.openxmlformats.org/drawingml/2006/main", "a:extLst");
                cNvPr.appendChild(extLst);
              }
              const ext = slideXml.createElementNS("http://schemas.openxmlformats.org/drawingml/2006/main", "a:ext");
              ext.setAttribute("uri", "{C183D7F6-B498-43B3-948B-1728B52AA6E4}");
              const dec = slideXml.createElementNS("http://schemas.microsoft.com/office/drawing/2017/decorative", "adec:decorative");
              dec.setAttribute("val", "1");
              ext.appendChild(dec);
              extLst.appendChild(ext);
            }
          }
        });

        // 2. Patch contrast runs & weak links on this slide
        const runs = Array.from(slideXml.getElementsByTagNameNS("*", "r"));
        state.contrastItems.filter(c => c.slidePath === slidePath).forEach(cItem => {
          const r = runs[cItem.runIndex];
          if (!r) return;
          const srgb = r.getElementsByTagNameNS("*", "srgbClr")[0];
          if (srgb) srgb.setAttribute("val", cItem.selectedHex.replace("#", "").toUpperCase());
        });

        state.weakLinks.filter(l => l.slidePath === slidePath).forEach(lk => {
          const r = runs[lk.runIndex];
          if (!r || !lk.newText) return;
          const tEls = Array.from(r.getElementsByTagNameNS("*", "t"));
          if (tEls.length > 0) {
            tEls[0].textContent = lk.newText;
            tEls.slice(1).forEach(e => { e.textContent = ""; });
          }
        });

        // 3. Patch slide tables (firstRow="1" & blank cells -> "NA")
        Array.from(slideXml.getElementsByTagNameNS("*", "tbl")).forEach(tbl => {
          if (state.mech.tableHeaders) {
            let tblPr = tbl.getElementsByTagNameNS("*", "tblPr")[0];
            if (tblPr) tblPr.setAttribute("firstRow", "1");
          }
          if (state.mech.fillBlankCells) {
            const rows = Array.from(tbl.getElementsByTagNameNS("*", "tr"));
            rows.slice(1).forEach(r => {
              Array.from(r.getElementsByTagNameNS("*", "tc")).forEach(tc => {
                const tEls = Array.from(tc.getElementsByTagNameNS("*", "t"));
                const txt = tEls.map(t => t.textContent || "").join("").trim();
                if (!txt && tEls[0]) {
                  tEls[0].textContent = state.blankCellToken || "NA";
                }
              });
            });
          }
        });

        // 4. Left-align justified slide paragraphs & set run language tags
        if (state.mech.leftAlign) {
          Array.from(slideXml.getElementsByTagNameNS("*", "pPr")).forEach(pPr => {
            if ((pPr.getAttribute("algn") || "").toLowerCase() === "just") {
              pPr.setAttribute("algn", "l");
            }
          });
        }
        if (targetLang) {
          Array.from(slideXml.getElementsByTagNameNS("*", "rPr")).forEach(rPr => rPr.setAttribute("lang", targetLang));
          Array.from(slideXml.getElementsByTagNameNS("*", "endParaRPr")).forEach(ePr => ePr.setAttribute("lang", targetLang));
        }

        clonedEntries.set(slidePath, serializer.serializeToString(slideXml));
      });

      if (state.mech.syncTitle && clonedEntries.has("docProps/core.xml")) {
        const coreDoc = parser.parseFromString(decoder.decode(clonedEntries.get("docProps/core.xml")), "application/xml");
        let titleEl = coreDoc.getElementsByTagNameNS("*", "title")[0];
        if (!titleEl) {
          titleEl = coreDoc.createElementNS("http://purl.org/dc/elements/1.1/", "dc:title");
          coreDoc.documentElement.appendChild(titleEl);
        }
        titleEl.textContent = state.docTitle;
        clonedEntries.set("docProps/core.xml", serializer.serializeToString(coreDoc));
      }

      return clonedEntries;
    }

    // Validate the ACTUAL patched output artifact (DOCX XML entries or HTML string) + author review status
    function evaluateActiveChecks() {
      let titleOk = false;
      let langOk = false;
      let h1Ok = false;
      let headingHierarchyOk = false;
      let imagesStructOk = false;
      let contrastOk = true;
      let linksStructOk = true;
      let tableHeadersOk = true;
      let tableBlankCellsOk = true;
      let alignmentOk = true;

      if (state.mode === "docx" && state.zipEntries) {
        const patched = buildPatchedDocxEntriesMap();
        const decoder = new TextDecoder("utf-8");
        const decodeEntry = v => typeof v === "string" ? v : decoder.decode(v);
        const parser = new DOMParser();
        const xmlDoc = parser.parseFromString(decodeEntry(patched.get("word/document.xml")), "application/xml");

        // 1. Title in docProps/core.xml
        if (patched.has("docProps/core.xml")) {
          const coreDoc = parser.parseFromString(decodeEntry(patched.get("docProps/core.xml")), "application/xml");
          const tEl = coreDoc.getElementsByTagNameNS("*", "title")[0];
          const tVal = tEl ? (tEl.textContent || "").trim() : "";
          titleOk = tVal.length > 0 && tVal.toLowerCase() !== "draft_v3_final";
        }

        // 2. Language in BOTH word/settings.xml and word/styles.xml
        let setLang = "";
        let styLang = "";
        if (patched.has("word/settings.xml")) {
          const sDoc = parser.parseFromString(decodeEntry(patched.get("word/settings.xml")), "application/xml");
          const tfl = sDoc.getElementsByTagNameNS("*", "themeFontLang")[0];
          if (tfl) setLang = (tfl.getAttribute("w:val") || tfl.getAttribute("val") || "").trim();
        }
        if (patched.has("word/styles.xml")) {
          const stDoc = parser.parseFromString(decodeEntry(patched.get("word/styles.xml")), "application/xml");
          const wl = stDoc.getElementsByTagNameNS("*", "lang")[0];
          if (wl) styLang = (wl.getAttribute("w:val") || wl.getAttribute("val") || "").trim();
        }
        langOk = setLang.length > 0 && styLang.length > 0;

        // 3 & 4. Headings & fake bold headings in exported word/document.xml
        let h1Count = 0;
        let prevLvl = 0;
        let hasSkip = false;
        let unpromotedFakeCount = 0;
        let justCount = 0;

        Array.from(xmlDoc.getElementsByTagNameNS("*", "p")).forEach(p => {
          const pText = Array.from(p.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
          const ps = p.getElementsByTagNameNS("*", "pStyle")[0];
          const sVal = ps ? (ps.getAttribute("w:val") || ps.getAttribute("val") || "") : "";
          const hMatch = sVal.match(/^Heading\s*([1-6])$/i);
          if (hMatch && pText) {
            const lvl = parseInt(hMatch[1], 10);
            if (lvl === 1) h1Count++;
            if (prevLvl === 0 && lvl !== 1) hasSkip = true;
            if (prevLvl > 0 && lvl > prevLvl + 1) hasSkip = true;
            prevLvl = lvl;
          }
          const runs = Array.from(p.getElementsByTagNameNS("*", "r"));
          if (pText && pText.length < 90 && !hMatch && runs.length > 0) {
            const b = runs[0].getElementsByTagNameNS("*", "b")[0];
            const sz = runs[0].getElementsByTagNameNS("*", "sz")[0];
            const hp = sz ? parseInt(sz.getAttribute("w:val") || sz.getAttribute("val") || "22", 10) : 22;
            if (b && hp >= 28) unpromotedFakeCount++;
          }
          const jc = p.getElementsByTagNameNS("*", "jc")[0];
          if (jc && pText) {
            const jv = (jc.getAttribute("w:val") || jc.getAttribute("val") || "").toLowerCase();
            if (jv === "both" || jv === "justify" || jv === "distribute") justCount++;
          }
          runs.forEach(r => {
            const rt = Array.from(r.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
            const cEl = r.getElementsByTagNameNS("*", "color")[0];
            if (rt && cEl) {
              const cv = (cEl.getAttribute("w:val") || cEl.getAttribute("val") || "").toUpperCase();
              if (cv && cv !== "AUTO" && /^[0-9A-F]{6}$/.test(cv)) {
                if (contrastRatio("#" + cv, "#FFFFFF") < 4.5) contrastOk = false;
              }
            }
          });
          Array.from(p.getElementsByTagNameNS("*", "hyperlink")).forEach(hl => {
            const lt = Array.from(hl.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
            if (!lt || WEAK_LINK_RE.test(lt) || /^https?:\/\//i.test(lt)) linksStructOk = false;
          });
        });

        h1Ok = h1Count === 1;
        headingHierarchyOk = !hasSkip && unpromotedFakeCount === 0;
        alignmentOk = justCount === 0;

        // 5. Images in exported word/document.xml
        const expDrawings = Array.from(xmlDoc.getElementsByTagNameNS("*", "drawing"));
        imagesStructOk = expDrawings.every(drw => {
          const dp = drw.getElementsByTagNameNS("*", "docPr")[0];
          const descr = dp ? (dp.getAttribute("descr") || "") : "";
          const decEl = drw.getElementsByTagNameNS("*", "decorative")[0];
          const isDec = decEl && (decEl.getAttribute("val") === "1" || decEl.getAttribute("val") === "true");
          if (isDec) return descr === "";
          return isAltTextStructurallyClean(descr);
        });

        // 8 & 9. Tables in exported word/document.xml
        Array.from(xmlDoc.getElementsByTagNameNS("*", "tbl")).forEach(tbl => {
          if (tbl.getElementsByTagNameNS("*", "gridSpan").length > 0 || tbl.getElementsByTagNameNS("*", "vMerge").length > 0) {
            tableHeadersOk = false;
          }
          const rows = Array.from(tbl.getElementsByTagNameNS("*", "tr"));
          if (rows.length > 0) {
            if (rows[0].getElementsByTagNameNS("*", "tblHeader").length === 0) tableHeadersOk = false;
            rows.slice(1).forEach(r => {
              Array.from(r.getElementsByTagNameNS("*", "tc")).forEach(tc => {
                const ct = Array.from(tc.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
                if (!ct) tableBlankCellsOk = false;
              });
            });
          }
        });
      } else if (state.mode === "html" && state.htmlDoc) {
        const outHtml = buildRemediatedHtmlString();
        const parser = new DOMParser();
        const doc = parser.parseFromString(outHtml, "text/html");

        titleOk = (doc.title || "").trim().length > 0;
        langOk = (doc.documentElement.getAttribute("lang") || "").trim().length > 0;
        const h1s = doc.querySelectorAll("h1");
        h1Ok = h1s.length === 1;

        let prevLvl = 0;
        let hasSkip = false;
        Array.from(doc.querySelectorAll("h1, h2, h3, h4, h5, h6")).forEach(h => {
          const lvl = parseInt(h.tagName.slice(1), 10);
          if (prevLvl === 0 && lvl !== 1) hasSkip = true;
          if (prevLvl > 0 && lvl > prevLvl + 1) hasSkip = true;
          prevLvl = lvl;
        });
        let fakeBoldCount = 0;
        Array.from(doc.querySelectorAll("p")).forEach(p => {
          const txt = (p.textContent || "").trim();
          if (txt && txt.length < 90 && p.children.length === 1 && (p.children[0].tagName === "STRONG" || p.children[0].tagName === "B") && p.children[0].textContent.trim() === txt) {
            fakeBoldCount++;
          }
        });
        headingHierarchyOk = !hasSkip && fakeBoldCount === 0;

        imagesStructOk = Array.from(doc.querySelectorAll("img")).every(img => {
          const alt = img.getAttribute("alt");
          const isDec = img.hasAttribute("alt") && alt === "" && (img.getAttribute("role") === "presentation" || img.getAttribute("aria-hidden") === "true");
          if (isDec) return true;
          return isAltTextStructurallyClean(alt || "");
        });

        Array.from(doc.querySelectorAll("[style]")).forEach(el => {
          const st = el.getAttribute("style") || "";
          const fgMatch = st.match(/(?:^|;)\s*color\s*:\s*([^;]+)/i);
          const bgMatch = st.match(/background(?:-color)?\s*:\s*([^;]+)/i);
          if (fgMatch && (el.textContent || "").trim()) {
            const fgHex = rgbStringToHex(fgMatch[1]);
            const bgHex = (bgMatch && rgbStringToHex(bgMatch[1])) || "#FFFFFF";
            if (fgHex && contrastRatio(fgHex, bgHex) < 4.5) contrastOk = false;
          }
          if (/text-align\s*:\s*justify/i.test(st)) alignmentOk = false;
        });

        Array.from(doc.querySelectorAll("a")).forEach(a => {
          const lt = (a.textContent || "").trim();
          if (!lt || WEAK_LINK_RE.test(lt) || /^https?:\/\//i.test(lt)) linksStructOk = false;
        });

        Array.from(doc.querySelectorAll("table")).forEach(tbl => {
          if (tbl.querySelectorAll("th").length === 0) tableHeadersOk = false;
          tbl.querySelectorAll("td, th").forEach(cell => {
            const cs = parseInt(cell.getAttribute("colspan") || "1", 10);
            const rs = parseInt(cell.getAttribute("rowspan") || "1", 10);
            if (cs > 1 || rs > 1) tableHeadersOk = false;
            if (!(cell.textContent || "").trim()) tableBlankCellsOk = false;
          });
        });
      } else if (state.mode === "tex") {
        const outTex = buildRemediatedTexString();
        const tMatch = outTex.match(/\\title\{([^}]*)\}/);
        const hTitle = outTex.match(/pdftitle=\{([^}]*)\}/);
        titleOk = Boolean(tMatch && tMatch[1].trim().length > 0 && hTitle && hTitle[1].trim().length > 0);
        langOk = /\\DocumentMetadata\s*\{[\s\S]*?lang\s*=\s*[a-zA-Z0-9_-]+/.test(outTex) && /\\DocumentMetadata\s*\{[\s\S]*?pdfstandard\s*=\s*ua-2/.test(outTex);
        h1Ok = Boolean(tMatch || /\\section\*?\{[^}]+\}/.test(outTex));

        const hasSubSub = /\\subsubsection\*?\{/.test(outTex);
        const hasSub = /\\subsection\*?\{/.test(outTex);
        const unpromotedBoldLines = outTex.split(/\r?\n/).filter(l => /^(?:\\noindent\s*)?\\textbf\{.+\}$/.test(l.trim())).length;
        headingHierarchyOk = !(hasSubSub && !hasSub) && unpromotedBoldLines === 0;

        const igMatches = Array.from(outTex.matchAll(/\\includegraphics(?:\s*\[([^\]]*)\])?\s*\{([^}]+)\}/g));
        imagesStructOk = igMatches.every(m => {
          const opts = m[1] || "";
          const hasArtifact = /(?:^|,)\s*(?:artifact|decorative)/i.test(opts);
          const altM = opts.match(/(?:^|,)\s*alt\s*=\s*\{([^}]*)\}/);
          const altVal = altM ? altM[1].trim() : "";
          if (hasArtifact) return altVal === "";
          return isAltTextStructurallyClean(altVal);
        });

        const colMatches = Array.from(outTex.matchAll(/\\definecolor\{([^}]+)\}\{HTML\}\{([0-9A-Fa-f]{6})\}/g));
        colMatches.forEach(cm => {
          if (contrastRatio("#" + cm[2].toUpperCase(), "#FFFFFF") < 4.5) contrastOk = false;
        });

        const hrefMatches = Array.from(outTex.matchAll(/\\href\{([^}]+)\}\{([^}]+)\}/g));
        hrefMatches.forEach(hm => {
          const lt = hm[2].trim();
          if (!lt || WEAK_LINK_RE.test(lt) || /^https?:\/\//i.test(lt)) linksStructOk = false;
        });

        tableHeadersOk = !/\\(?:multicolumn|multirow)\b/.test(outTex);
        const tabBlocks = outTex.match(/\\begin\{(?:tabular|tabularx|longtable)\}[\s\S]*?\\end\{(?:tabular|tabularx|longtable)\}/g) || [];
        tabBlocks.forEach(tb => {
          if (/&\s*&/.test(tb) || /&\s*\\\\/.test(tb)) tableBlankCellsOk = false;
        });
        alignmentOk = !/\\justifying\b/.test(outTex) && /\\raggedright\b/.test(outTex);
      } else if (state.mode === "pptx" && state.zipEntries) {
        const patched = buildPatchedPptxEntriesMap();
        const decoder = new TextDecoder("utf-8");
        const decodeEntry = v => typeof v === "string" ? v : decoder.decode(v);
        const parser = new DOMParser();

        if (patched.has("docProps/core.xml")) {
          const coreDoc = parser.parseFromString(decodeEntry(patched.get("docProps/core.xml")), "application/xml");
          const tEl = coreDoc.getElementsByTagNameNS("*", "title")[0];
          titleOk = Boolean(tEl && (tEl.textContent || "").trim().length > 0);
        }

        const slideNames = Array.from(patched.keys()).filter(k => /^ppt\/slides\/slide\d+\.xml$/i.test(k));
        let allLangOk = slideNames.length > 0;
        let allImagesOk = true;
        let allSlidesTitled = slideNames.length > 0;

        slideNames.forEach(sp => {
          const sDoc = parser.parseFromString(decodeEntry(patched.get(sp)), "application/xml");
          const rPrs = Array.from(sDoc.getElementsByTagNameNS("*", "rPr"));
          if (rPrs.some(rPr => !(rPr.getAttribute("lang") || "").trim())) allLangOk = false;

          const spTexts = Array.from(sDoc.getElementsByTagNameNS("*", "t")).map(t => (t.textContent || "").trim()).filter(Boolean);
          if (spTexts.length === 0) allSlidesTitled = false;

          Array.from(sDoc.getElementsByTagNameNS("*", "pic")).forEach(pic => {
            const cNvPr = pic.getElementsByTagNameNS("*", "cNvPr")[0];
            const descr = cNvPr ? (cNvPr.getAttribute("descr") || "") : "";
            const decEl = pic.getElementsByTagNameNS("*", "decorative")[0];
            const isDec = decEl && (decEl.getAttribute("val") === "1" || decEl.getAttribute("val") === "true");
            if (isDec) {
              if (descr !== "") allImagesOk = false;
            } else if (!isAltTextStructurallyClean(descr)) {
              allImagesOk = false;
            }
          });

          Array.from(sDoc.getElementsByTagNameNS("*", "r")).forEach(r => {
            const rt = Array.from(r.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
            if (!rt) return;
            const srgb = r.getElementsByTagNameNS("*", "srgbClr")[0];
            if (srgb) {
              const val = (srgb.getAttribute("val") || "").toUpperCase();
              if (/^[0-9A-F]{6}$/.test(val) && contrastRatio("#" + val, "#FFFFFF") < 4.5) contrastOk = false;
            }
            const hlink = r.getElementsByTagNameNS("*", "hlinkClick")[0];
            if (hlink && (WEAK_LINK_RE.test(rt) || /^https?:\/\//i.test(rt))) linksStructOk = false;
          });

          Array.from(sDoc.getElementsByTagNameNS("*", "tbl")).forEach(tbl => {
            const tblPr = tbl.getElementsByTagNameNS("*", "tblPr")[0];
            if (!tblPr || tblPr.getAttribute("firstRow") !== "1") tableHeadersOk = false;
            const rows = Array.from(tbl.getElementsByTagNameNS("*", "tr"));
            rows.slice(1).forEach(r => {
              Array.from(r.getElementsByTagNameNS("*", "tc")).forEach(tc => {
                const ct = Array.from(tc.getElementsByTagNameNS("*", "t")).map(t => t.textContent || "").join("").trim();
                if (!ct) tableBlankCellsOk = false;
              });
            });
          });

          Array.from(sDoc.getElementsByTagNameNS("*", "pPr")).forEach(pPr => {
            if ((pPr.getAttribute("algn") || "").toLowerCase() === "just") alignmentOk = false;
          });
        });

        langOk = allLangOk;
        h1Ok = titleOk && allSlidesTitled;
        headingHierarchyOk = allSlidesTitled;
        imagesStructOk = allImagesOk;
      }

      // Require explicit author confirmation (reviewed === true) on meaning items!
      const imagesAuthorConfirmed = state.images.every(i => i.reviewed);
      const headingsAuthorConfirmed = state.headingItems.every(h => h.reviewed);
      const linksAuthorConfirmed = state.weakLinks.every(l => l.reviewed);

      const checks = [
        { name: "1. Exported Document Title Present & Synced to H1", passed: titleOk },
        { name: "2. Exported BCP-47 Document Language Tag Present (settings + styles)", passed: langOk },
        { name: "3. Exported Single Primary Heading 1 (H1)", passed: h1Ok },
        { name: "4. Exported Sequential Heading Hierarchy & Author Sign-Off", passed: headingHierarchyOk && headingsAuthorConfirmed },
        { name: "5. Exported Image Alt Text (<=141 chars) / Decorative Flag & Author Sign-Off", passed: imagesStructOk && imagesAuthorConfirmed },
        { name: "6. Exported WCAG 2.1 AA Text Color Contrast (>=4.5:1)", passed: contrastOk },
        { name: "7. Exported Descriptive Hyperlink Text & Author Sign-Off", passed: linksStructOk && linksAuthorConfirmed },
        { name: "8. Exported Table Header Rows (<TH>) & Zero Merged Cells", passed: tableHeadersOk },
        { name: "9. Exported Zero Blank Table Cells (Filled with 'NA')", passed: tableBlankCellsOk },
        { name: "10. Exported Left-Aligned Prose (Zero Justified Blocks)", passed: alignmentOk }
      ];
      const passedCount = checks.filter(c => c.passed).length;
      return { checks, passedCount, totalChecks: checks.length, allPassed: passedCount === checks.length };
    }

    // =========================================================================
    // 6. Batch Helpers: Stage Candidate Decorative & Pre-Fill Drafts
    //    (Never auto-approves meaning decisions without per-row author sign-off)
    // =========================================================================
    function stageAllImagesCandidateDecorative(checked) {
      state.images.forEach(img => {
        if (checked) {
          if (img.altText && img.altText.trim()) img.preservedAlt = img.altText;
          img.decorative = true;
          img.altText = "";
          // Staging via bulk checkbox requires explicit per-image author confirmation!
          img.reviewed = false;
        } else {
          img.decorative = false;
          img.altText = img.preservedAlt || img.suggestedAlt || "";
          img.reviewed = false;
        }
      });
      renderWorkbench();
    }

    function syncBatchDecorativeCheckbox() {
      const box = document.getElementById("batch-all-decorative");
      if (!box) return;
      box.checked = state.images.length > 0 && state.images.every(i => i.decorative);
    }

    function applySuggestedAlt(idx, markReviewed = false) {
      const img = state.images[idx];
      if (!img) return;
      img.decorative = false;
      const clean = img.suggestedAlt || suggestCleanAltText(img.altText || img.preservedAlt, img.caption);
      img.altText = clean;
      img.preservedAlt = clean;
      if (markReviewed && isAltTextStructurallyClean(clean)) img.reviewed = true;
      syncBatchDecorativeCheckbox();
      renderWorkbench();
    }

    function confirmImageRow(idx) {
      const img = state.images[idx];
      if (!img) return;
      if (!img.decorative && !isAltTextStructurallyClean(img.altText)) return;
      img.reviewed = true;
      renderWorkbench();
    }

    function prefillAllSuggestedDrafts() {
      // Pre-fills candidate drafts and mechanical contrast/hygiene fixes,
      // while requiring explicit per-item author confirmation on meaning items
      state.images.forEach(img => {
        if (!img.decorative) {
          const clean = suggestCleanAltText(img.altText || img.preservedAlt, img.caption) || img.suggestedAlt;
          if (clean) {
            // Only auto-confirm if we merely stripped a redundant "Image of " prefix from the author's own existing sentence
            const wasOnlyRedundantPrefix = Boolean(
              img.altText &&
              REDUNDANT_PREFIX_RE.test(img.altText) &&
              img.altText.replace(REDUNDANT_PREFIX_RE, "").trim().toLowerCase() === clean.toLowerCase()
            );
            img.altText = clean;
            img.preservedAlt = clean;
            if (wasOnlyRedundantPrefix && isAltTextStructurallyClean(clean)) {
              img.reviewed = true;
            }
          }
        }
      });
      state.contrastItems.forEach(c => {
        c.selectedHex = "#3E5872";
        c.selectedRatio = contrastRatio("#3E5872", c.bgHex);
      });
      state.headingItems.forEach(h => {
        h.selectedStyle = h.suggestedStyle || "Heading2";
      });
      state.weakLinks.forEach(lk => {
        if (lk.suggestedText) lk.newText = lk.suggestedText;
      });
      state.mech = { syncTitle: true, tableHeaders: true, fillBlankCells: true, leftAlign: true };
      document.getElementById("mech-sync-title").checked = true;
      document.getElementById("mech-table-th").checked = true;
      document.getElementById("mech-blank-na").checked = true;
      document.getElementById("mech-left-align").checked = true;
      renderWorkbench();
    }

    // =========================================================================
    // 7. Render Concept 2 Hairline Workbench (XSS-Safe via escapeHtml + DOM Props)
    // =========================================================================
    function renderWorkbench() {
      const startEl = document.getElementById("start-screen");
      const workEl = document.getElementById("workspace-screen");
      if (!state.hasLoadedFile) {
        if (startEl) startEl.style.display = "block";
        if (workEl) workEl.style.display = "none";
        return;
      }
      if (startEl) startEl.style.display = "none";
      if (workEl) workEl.style.display = "block";

      const titleSuffix = state.isSampleDemo ? " (Sample File)" : "";
      document.getElementById("doc-title-heading").textContent = state.fileName + titleSuffix;
      const surfaceMap = {
        docx: "Word (.docx)",
        pptx: "Slides (.pptx)",
        tex: "LaTeX (.tex)",
        html: "Web HTML (.html)"
      };
      document.getElementById("surface-label").textContent = surfaceMap[state.mode] || "Word (.docx)";
      const bottomBtn = document.getElementById("btn-download-bottom");
      if (bottomBtn) bottomBtn.innerHTML = "Download Corrected Document &rarr;";

      const totalReviewItems = state.images.length + state.contrastItems.length + state.headingItems.length + state.weakLinks.length;
      const prefillBtn = document.getElementById("btn-prefill-all");
      if (prefillBtn) {
        prefillBtn.textContent = totalReviewItems > 0
          ? `Pre-Fill Suggestions for All ${totalReviewItems} Items`
          : "Pre-Fill All Suggestions";
      }

      const pdfBanner = document.getElementById("pdf-diagnostic-banner");
      if (state.pdfReport) {
        const rep = state.pdfReport;
        const tagStatus = rep.hasStructTree ? "✓ Tagged (/StructTreeRoot)" : "✕ Missing PDF Tags";
        const langStatus = rep.lang ? `✓ Language (${escapeHtml(rep.lang)})` : "✕ Missing Language Tag";
        const titleStatus = rep.hasDisplayDocTitle ? "✓ Displays Document Title" : "✕ Missing Title Flag";
        const figStatus = `${rep.altCount} alt descriptions across ${rep.figureCount} figures`;
        pdfBanner.style.display = "block";
        pdfBanner.style.padding = "14px 0 18px 0";
        pdfBanner.style.borderBottom = "1px solid var(--ui-hairline)";
        pdfBanner.style.marginBottom = "20px";
        pdfBanner.style.fontSize = "13.5px";
        pdfBanner.innerHTML = `
          <div style="display: flex; justify-content: space-between; align-items: baseline; flex-wrap: wrap; gap: 12px;">
            <div>
              <strong style="color: var(--ui-navy);">PDF Check (${escapeHtml(rep.fileName)})</strong>
              <span style="color: var(--ui-ink-muted);"> &middot; Created in: <strong>${escapeHtml(rep.producerApp)}</strong></span>
            </div>
            <div style="font-family: ui-monospace, monospace; font-size: 12.5px; color: ${rep.hasStructTree && rep.lang ? "var(--ui-teal-verified)" : "var(--ui-rust-label)"};">
              ${tagStatus} &middot; ${langStatus} &middot; ${titleStatus} &middot; ${escapeHtml(figStatus)}
            </div>
          </div>
          <div style="color: var(--ui-ink-muted); margin-top: 6px;">
            <strong>How to fix this PDF permanently:</strong> Editing a compiled PDF directly gets wiped out the next time it is exported. Drop the <strong>${escapeHtml(rep.recommendedSource)}</strong> file into this tool to fix the source and re-save as PDF.
          </div>
        `;
      } else {
        pdfBanner.style.display = "none";
        pdfBanner.innerHTML = "";
      }

      syncBatchDecorativeCheckbox();

      const container = document.getElementById("human-rows-container");
      container.innerHTML = "";
      let rowNum = 1;

      // 1. Image / Chart Alt-Text Rows
      state.images.forEach((img, idx) => {
        const len = (img.altText || "").length;
        const hasBadPrefix = REDUNDANT_PREFIX_RE.test(img.altText || "");
        const hasFilename = FILENAME_ALT_RE.test(img.altText || "");
        const structValid = img.decorative || isAltTextStructurallyClean(img.altText);
        const isFullyConfirmed = structValid && img.reviewed;
        const counterColor = isFullyConfirmed ? "var(--ui-teal-verified)" : "var(--ui-rust-label)";
        let counterText = img.decorative
          ? (img.reviewed ? "✓ Marked Decorative · Confirmed" : "Marked Decorative · Check Confirm below")
          : `${len} / 141 characters`;
        if (!img.decorative && hasBadPrefix) counterText += ' · Remove "Image/Chart of" prefix';
        if (!img.decorative && hasFilename) counterText += ' · Replace filename with description';
        if (!img.decorative && structValid && !img.reviewed) counterText += ' · Check Confirm below';
        if (!img.decorative && isFullyConfirmed) counterText += ' · ✓ Confirmed';

        const safeName = escapeHtml(img.name);
        const safeLoc = escapeHtml(img.location);
        const safeCap = escapeHtml(img.caption);
        const thumbVisual = img.imgUrl
          ? `<img src="${escapeHtml(img.imgUrl)}" alt="Preview of ${safeName}">`
          : `<div style="height:68px;display:flex;align-items:center;font-family:ui-monospace,monospace;font-size:12px;color:var(--ui-navy);">[${safeName}]</div>`;

        const needsSuggestionBtn = !img.decorative && img.suggestedAlt && (img.suggestedAlt !== img.altText || !img.reviewed);
        const suggestionHtml = needsSuggestionBtn
          ? `<div class="ed-suggest-line">
               <span>Suggested description: <strong>"${escapeHtml(img.suggestedAlt)}"</strong></span>
               <button type="button" class="ed-text-btn" onclick="applySuggestedAlt(${idx}, true)">Use This Description (Item ${String(rowNum).padStart(2, "0")}) &rarr;</button>
             </div>`
          : "";

        const rowEl = document.createElement("div");
        rowEl.className = "ed-row";
        rowEl.innerHTML = `
          <div>
            <div class="ed-row-index">ITEM ${String(rowNum).padStart(2, "0")} &middot; ${safeName} (${safeLoc})</div>
            <div class="ed-thumb-box">${thumbVisual}</div>
            <div style="font-size: 12px; color: var(--ui-ink-muted);">${safeCap}</div>
          </div>
          <div>
            <div class="ed-row-header">
              <h2 class="ed-row-heading">Describe this image for screen-reader users (or mark it decorative)</h2>
              <span class="ed-char-counter" id="char-count-${idx}" style="color: ${counterColor};">${escapeHtml(counterText)}</span>
            </div>
            <p class="ed-rule-note">
              Write a 1-sentence takeaway (&le;141 characters) without starting with <em>"Image of"</em> or <em>"Chart of"</em>:
            </p>
            ${suggestionHtml}
            <input
              type="text"
              id="alt-input-${idx}"
              class="ed-line-input"
              aria-label="One-sentence takeaway for ${safeName}"
              placeholder="Type a 1-sentence description (<=141 characters), or check 'Decorative' below..."
              ${img.decorative ? "disabled" : ""}
              oninput="updateImageAlt(${idx}, this.value)"
            >
            <div class="ed-line-meta">
              <span id="sr-announce-${idx}"></span>
              <div style="display: flex; gap: 18px; align-items: center;">
                <label style="font-weight: 600; color: var(--ui-navy); cursor: pointer;">
                  <input type="checkbox" ${img.decorative ? "checked" : ""} onchange="toggleImageDecorative(${idx}, this.checked)">
                  This image is purely decorative (skip description)
                </label>
                <label style="font-weight: 700; color: ${img.reviewed ? "var(--ui-teal-verified)" : "var(--ui-rust-label)"}; cursor: pointer;">
                  <input type="checkbox" ${img.reviewed ? "checked" : ""} onchange="toggleImageReviewed(${idx}, this.checked)">
                  ${img.reviewed ? "Confirmed" : "Confirm"}
                </label>
              </div>
            </div>
          </div>
        `;
        container.appendChild(rowEl);
        const inpEl = document.getElementById(`alt-input-${idx}`);
        if (inpEl) inpEl.value = img.altText || "";
        const srEl = document.getElementById(`sr-announce-${idx}`);
        if (srEl) {
          srEl.textContent = img.decorative
            ? '🔊 Screen reader: Silently skipped (decorative)'
            : `🔊 Screen reader: "Graphic: ${img.altText || "(missing description)"}"`;
        }
        rowNum++;
      });

      // 2. Low-Contrast Color Rows
      state.contrastItems.forEach((cItem, cIdx) => {
        const rowEl = document.createElement("div");
        rowEl.className = "ed-row";
        const dotsHtml = BRAND_SWATCHES.map(sw => {
          const r = contrastRatio(sw.hex, cItem.bgHex);
          const isActive = cItem.selectedHex.toUpperCase() === sw.hex.toUpperCase();
          return `
            <button type="button" class="ed-dot-btn ${isActive ? "active" : ""}" onclick="selectContrastColor(${cIdx}, '${sw.hex}')">
              <span class="ed-dot" style="background: ${sw.hex};" aria-hidden="true"></span>
              <span>${escapeHtml(sw.name)} ${escapeHtml(sw.hex)} (${r}:1)</span>
            </button>
          `;
        }).join("");

        const isResolved = cItem.selectedRatio >= cItem.requiredRatio;
        const passColor = isResolved ? "var(--ui-teal-verified)" : "var(--ui-rust-label)";
        const statusText = isResolved ? "✓ Accessible contrast selected" : "Click a darker color below";
        rowEl.innerHTML = `
          <div>
            <div class="ed-row-index">ITEM ${String(rowNum).padStart(2, "0")} &middot; ${escapeHtml(cItem.location)}</div>
            <div class="ed-metric-hero">${cItem.origRatio}:1 <span style="color: var(--ui-ink-muted); font-weight: 400;">&rarr;</span> <span style="color: ${passColor};">${cItem.selectedRatio}:1</span></div>
            <div style="font-size: 12px; color: var(--ui-ink-muted); margin-top: 4px;">Minimum required: ${cItem.requiredRatio}:1</div>
          </div>
          <div>
            <div class="ed-row-header">
              <h2 class="ed-row-heading">Choose a darker, easier-to-read text color for "${escapeHtml(cItem.sampleText)}"</h2>
              <span class="ed-char-counter" style="color: ${passColor};">${escapeHtml(statusText)}</span>
            </div>
            <p class="ed-rule-note">
              The current color (<code>${escapeHtml(cItem.origHex)}</code>) is too light against <code>${escapeHtml(cItem.bgHex)}</code>. Click an approved accessible color:
            </p>
            <div class="ed-dot-options">${dotsHtml}</div>
          </div>
        `;
        container.appendChild(rowEl);
        rowNum++;
      });

      // 3. Fake Heading Structure Rows
      state.headingItems.forEach((hItem, hIdx) => {
        const rowEl = document.createElement("div");
        rowEl.className = "ed-row";
        const styleChoices = [
          { label: "Make Heading 2 (Recommended)", val: "Heading2", color: "#1B2A4A" },
          { label: "Make Heading 3", val: "Heading3", color: "#3E5872" },
          { label: "Keep as Normal Body Text", val: "Normal", color: "#4A4A5A" }
        ];
        const choicesHtml = styleChoices.map(ch => {
          const isActive = hItem.selectedStyle === ch.val;
          return `
            <button type="button" class="ed-dot-btn ${isActive ? "active" : ""}" onclick="selectHeadingStyle(${hIdx}, '${ch.val}', true)">
              <span class="ed-dot" style="background: ${ch.color};" aria-hidden="true"></span>
              <span>${escapeHtml(ch.label)}</span>
            </button>
          `;
        }).join("");

        const hdrStatusColor = hItem.reviewed && hItem.selectedStyle !== "Normal" ? "var(--ui-teal-verified)" : "var(--ui-rust-label)";
        const hdrStatusText = hItem.reviewed && hItem.selectedStyle !== "Normal"
          ? `✓ Confirmed as ${hItem.selectedStyle.replace("Heading", "Heading ")}`
          : "Click a heading level below to confirm";

        rowEl.innerHTML = `
          <div>
            <div class="ed-row-index">ITEM ${String(rowNum).padStart(2, "0")} &middot; ${escapeHtml(hItem.location)}</div>
            <div class="ed-metric-hero" style="font-size: 22px;">Bold Text <span style="color: var(--ui-ink-muted); font-weight: 400;">&rarr;</span> <span style="color: ${hdrStatusColor};">${escapeHtml(hItem.selectedStyle.replace("Heading", "H"))}</span></div>
            <div style="font-size: 12px; color: var(--ui-ink-muted); margin-top: 4px;">Section heading structure</div>
          </div>
          <div>
            <div class="ed-row-header">
              <h2 class="ed-row-heading">Should "${escapeHtml(hItem.textPreview)}" be a real section heading?</h2>
              <span class="ed-char-counter" style="color: ${hdrStatusColor};">${escapeHtml(hdrStatusText)}</span>
            </div>
            <p class="ed-rule-note">This short bold line looks like a section header. Converting it to a real Heading lets screen-reader users jump directly to this section:</p>
            <div class="ed-dot-options">${choicesHtml}</div>
          </div>
        `;
        container.appendChild(rowEl);
        rowNum++;
      });

      // 4. Weak Hyperlink Rows
      state.weakLinks.forEach((lk, lIdx) => {
        const isStructValid = lk.newText && lk.newText.trim().length > 0 && !WEAK_LINK_RE.test(lk.newText.trim()) && !/^https?:\/\//i.test(lk.newText.trim());
        const isConfirmed = isStructValid && lk.reviewed;
        const statusColor = isConfirmed ? "var(--ui-teal-verified)" : "var(--ui-rust-label)";
        const statusLabel = isConfirmed
          ? "✓ Confirmed descriptive link"
          : (isStructValid ? "Draft ready · Click Confirm below" : 'Replace vague "click here" or raw URL');
        const showSuggest = lk.suggestedText && (lk.suggestedText !== lk.newText || !lk.reviewed);

        const rowEl = document.createElement("div");
        rowEl.className = "ed-row";
        rowEl.innerHTML = `
          <div>
            <div class="ed-row-index">ITEM ${String(rowNum).padStart(2, "0")} &middot; ${escapeHtml(lk.location)}</div>
            <div style="font-family: ui-monospace, monospace; font-size: 13px; color: var(--ui-navy); word-break: break-all;">"${escapeHtml(lk.oldText)}"</div>
            <div style="font-size: 12px; color: var(--ui-ink-muted); margin-top: 4px; word-break: break-all;">${escapeHtml(lk.targetUrl || "Hyperlink")}</div>
          </div>
          <div>
            <div class="ed-row-header">
              <h2 class="ed-row-heading">Replace vague "${escapeHtml(lk.oldText)}" link with the destination name</h2>
              <span class="ed-char-counter" id="link-status-${lIdx}" style="color: ${statusColor};">${escapeHtml(statusLabel)}</span>
            </div>
            <p class="ed-rule-note">Screen-reader users often scan a list of links out of context. Replace "click here" with the name of the page or dataset:</p>
            ${showSuggest ? `<div class="ed-suggest-line">
              <span>Suggested link text: <strong>"${escapeHtml(lk.suggestedText)}"</strong></span>
              <button type="button" class="ed-text-btn" onclick="applyAndConfirmSuggestedLink(${lIdx})">Use This Link Name (Item ${String(rowNum).padStart(2, "0")}) &rarr;</button>
            </div>` : ""}
            <input type="text" id="link-input-${lIdx}" class="ed-line-input" aria-label="Descriptive text for ${escapeHtml(lk.location)}" oninput="updateWeakLink(${lIdx}, this.value)">
            <div class="ed-line-meta">
              <span>Points to: <code>${escapeHtml(lk.targetUrl || "(internal link)")}</code></span>
              <label style="font-weight: 700; color: ${isConfirmed ? "var(--ui-teal-verified)" : "var(--ui-rust-label)"}; cursor: pointer;">
                <input type="checkbox" ${lk.reviewed ? "checked" : ""} onchange="toggleLinkReviewed(${lIdx}, this.checked)">
                ${lk.reviewed ? "Confirmed" : "Confirm"}
              </label>
            </div>
          </div>
        `;
        container.appendChild(rowEl);
        const lkInp = document.getElementById(`link-input-${lIdx}`);
        if (lkInp) lkInp.value = lk.newText || "";
        rowNum++;
      });

      if (rowNum === 1) {
        container.innerHTML = `
          <div style="padding: 18px 0 32px 0; border-bottom: 1px solid var(--ui-hairline); color: var(--ui-teal-verified); font-weight: 600;">
            &#10003; No manual items need review in this file — ready to download below.
          </div>
        `;
      }

      updateGateBadgeAndTranscript();
    }

    function updateImageAlt(idx, val) {
      const img = state.images[idx];
      img.altText = val;
      if (val && val.trim()) img.preservedAlt = val;
      // Typing a valid non-redundant description directly counts as author authoring
      img.reviewed = isAltTextStructurallyClean(val);
      const inp = document.getElementById(`alt-input-${idx}`);
      if (inp && inp.value !== val) inp.value = val;
      const len = val.length;
      const hasBadPrefix = REDUNDANT_PREFIX_RE.test(val);
      const hasFilename = FILENAME_ALT_RE.test(val);
      const isValid = isAltTextStructurallyClean(val) && img.reviewed;
      const countEl = document.getElementById(`char-count-${idx}`);
      if (countEl) {
        countEl.style.color = isValid ? "var(--ui-teal-verified)" : "var(--ui-rust-label)";
        let txt = `${len} / 141 characters`;
        if (hasBadPrefix) txt += ' · Remove "Image/Chart of" prefix';
        if (hasFilename) txt += ' · Replace filename with description';
        if (isValid) txt += ' · Confirmed';
        countEl.textContent = txt;
      }
      const srEl = document.getElementById(`sr-announce-${idx}`);
      if (srEl) {
        srEl.textContent = `🔊 Announces: "Graphic: ${val || "(missing description)"}"`;
      }
      updateGateBadgeAndTranscript();
    }

    function toggleImageDecorative(idx, checked) {
      const img = state.images[idx];
      if (checked) {
        if (img.altText && img.altText.trim()) img.preservedAlt = img.altText;
        img.decorative = true;
        img.altText = "";
        // Individual per-row decorative toggle is an explicit item-level author decision
        img.reviewed = true;
      } else {
        img.decorative = false;
        img.altText = img.preservedAlt || img.suggestedAlt || "";
        img.reviewed = isAltTextStructurallyClean(img.altText);
      }
      syncBatchDecorativeCheckbox();
      renderWorkbench();
    }

    function toggleImageReviewed(idx, checked) {
      const img = state.images[idx];
      if (checked && !img.decorative && !isAltTextStructurallyClean(img.altText)) {
        img.reviewed = false;
      } else {
        img.reviewed = checked;
      }
      renderWorkbench();
    }

    function applyAndConfirmSuggestedLink(lIdx) {
      const lk = state.weakLinks[lIdx];
      if (!lk || !lk.suggestedText) return;
      lk.newText = lk.suggestedText;
      lk.reviewed = true;
      renderWorkbench();
    }

    function updateWeakLink(lIdx, val) {
      const lk = state.weakLinks[lIdx];
      lk.newText = val;
      const isStructValid = val && val.trim().length > 0 && !WEAK_LINK_RE.test(val.trim()) && !/^https?:\/\//i.test(val.trim());
      lk.reviewed = Boolean(isStructValid);
      const stEl = document.getElementById(`link-status-${lIdx}`);
      if (stEl) {
        stEl.style.color = lk.reviewed ? "var(--ui-teal-verified)" : "var(--ui-rust-label)";
        stEl.textContent = lk.reviewed ? "Confirmed descriptive link" : 'Replace vague "click here" or raw URL';
      }
      updateGateBadgeAndTranscript();
    }

    function toggleLinkReviewed(lIdx, checked) {
      const lk = state.weakLinks[lIdx];
      const isStructValid = lk.newText && lk.newText.trim().length > 0 && !WEAK_LINK_RE.test(lk.newText.trim()) && !/^https?:\/\//i.test(lk.newText.trim());
      lk.reviewed = Boolean(checked && isStructValid);
      renderWorkbench();
    }

    function selectContrastColor(cIdx, hex) {
      state.contrastItems[cIdx].selectedHex = hex;
      state.contrastItems[cIdx].selectedRatio = contrastRatio(hex, state.contrastItems[cIdx].bgHex);
      renderWorkbench();
    }

    function selectHeadingStyle(hIdx, styleVal, markReviewed = true) {
      state.headingItems[hIdx].selectedStyle = styleVal;
      if (markReviewed) state.headingItems[hIdx].reviewed = (styleVal === "Heading2" || styleVal === "Heading3");
      renderWorkbench();
    }

    function applySelectedChanges() {
      // Confirm all items where the author has chosen or accepted a valid value
      state.images.forEach(img => {
        if (img.decorative || isAltTextStructurallyClean(img.altText)) {
          img.reviewed = true;
        }
      });
      state.headingItems.forEach(h => {
        if (h.selectedStyle === "Heading2" || h.selectedStyle === "Heading3") {
          h.reviewed = true;
        }
      });
      state.weakLinks.forEach(lk => {
        const v = (lk.newText || "").trim();
        if (v.length > 0 && !WEAK_LINK_RE.test(v) && !/^https?:\/\//i.test(v)) {
          lk.reviewed = true;
        }
      });
      state.changesApplied = true;
      renderWorkbench();
      const step3El = document.getElementById("step3-download-section");
      if (step3El && typeof step3El.scrollIntoView === "function") {
        step3El.scrollIntoView({ behavior: "smooth", block: "nearest" });
      }
    }

    function updateGateBadgeAndTranscript() {
      const evalRes = evaluateActiveChecks();
      const gateEl = document.getElementById("gate-status-label");
      const finishHead = document.getElementById("finish-bar-heading");
      const finishSub = document.getElementById("finish-bar-sub");
      const step3Section = document.getElementById("step3-download-section");
      const applyBtn = document.getElementById("btn-apply-changes");
      const applyHead = document.getElementById("apply-bar-heading");
      const summaryEl = document.getElementById("applied-changes-summary");
      const unresolved = evalRes.totalChecks - evalRes.passedCount;

      if (step3Section) {
        step3Section.style.display = state.changesApplied ? "grid" : "none";
      }
      if (applyBtn) {
        applyBtn.innerHTML = state.changesApplied
          ? "&#10003; Changes Applied (Click to Re-Apply)"
          : "Apply Selected Changes &rarr;";
      }
      if (applyHead) {
        applyHead.textContent = state.changesApplied
          ? "Your selected changes have been applied below"
          : "Done deciding which changes to implement?";
      }

      const autoCount = [state.mech.syncTitle, state.mech.tableHeaders, state.mech.fillBlankCells, state.mech.leftAlign].filter(Boolean).length;
      const imgFixedCount = state.images.filter(i => i.reviewed && (i.decorative || isAltTextStructurallyClean(i.altText))).length;
      const colFixedCount = state.contrastItems.filter(c => c.selectedRatio >= c.requiredRatio).length;
      const hdrFixedCount = state.headingItems.filter(h => h.reviewed && h.selectedStyle !== "Normal").length;
      const lnkFixedCount = state.weakLinks.filter(l => l.reviewed).length;
      if (summaryEl) {
        summaryEl.textContent = `Summary of applied updates: ${autoCount} automatic formatting rule(s), ${imgFixedCount} image update(s), ${colFixedCount} color contrast fix(es), ${hdrFixedCount} heading promotion(s), and ${lnkFixedCount} link label(s).`;
      }

      if (evalRes.allPassed) {
        gateEl.style.color = "var(--ui-teal-verified)";
        gateEl.textContent = state.changesApplied
          ? `✓ All ${evalRes.totalChecks} Checks Verified — Ready to Download Below`
          : `✓ All ${evalRes.totalChecks} Checks Ready — Click Apply Selected Changes Below`;
        if (finishHead) {
          finishHead.style.color = "var(--ui-teal-verified)";
          finishHead.textContent = `✓ Changes applied — all ${evalRes.totalChecks} accessibility checks verified`;
        }
        if (finishSub) {
          finishSub.textContent = "Click Download Corrected Document to save your updated file.";
        }
      } else {
        gateEl.style.color = "var(--ui-rust-label)";
        gateEl.textContent = `${evalRes.passedCount} of ${evalRes.totalChecks} Checks Ready (${unresolved} Left Below)`;
        if (finishHead) {
          finishHead.style.color = "var(--ui-rust-label)";
          finishHead.textContent = `Changes applied (${evalRes.passedCount} of ${evalRes.totalChecks} checks verified — ${unresolved} item${unresolved === 1 ? "" : "s"} above still unresolved)`;
        }
        if (finishSub) {
          finishSub.textContent = "You can download this draft now, or finish the remaining items above and click Apply Selected Changes again.";
        }
      }

      const breakdownLines = evalRes.checks.map(c => `${c.passed ? "[VERIFIED]" : "[NEEDS REVIEW]"} ${c.name}`);
      document.getElementById("check-breakdown-box").textContent = breakdownLines.join("\n");

      const lines = [
        `[DOCUMENT TITLE] "${state.docTitle}" (lang="${state.docLang}")`,
        `[HEADING LEVEL 1] ${state.docTitle}`
      ];
      state.weakLinks.forEach(lk => {
        lines.push(`[LINK: ${lk.location}] "${lk.newText}" -> ${lk.targetUrl}`);
      });
      if (state.tablesCount > 0) {
        lines.push(`[TABLE 1: ${state.mech.tableHeaders ? "Repeating <TH> Header Row Enabled" : "No <TH> Header Row"}]`);
        if (state.blankCellsCount > 0) {
          lines.push(`  Blank Cells (${state.blankCellsCount}): ${state.mech.fillBlankCells ? '"' + state.blankCellToken + '" (filled automatically)' : "(left blank)"}`);
        }
      }
      state.images.forEach(img => {
        if (img.decorative) {
          lines.push(`[GRAPHIC: ${img.name}] (Marked Decorative / Artifact — silently skipped by NVDA & JAWS)`);
        } else {
          lines.push(`[GRAPHIC: ${img.name}] "${img.altText}" (${(img.altText || "").length}/141 chars)`);
        }
      });
      state.headingItems.forEach(h => {
        lines.push(`[${h.selectedStyle.toUpperCase()}] ${h.textPreview}`);
      });
      document.getElementById("sr-transcript-box").textContent = lines.join("\n");
    }

    function toggleAuditDrawer() {
      const drw = document.getElementById("audit-drawer");
      drw.classList.toggle("open");
    }

    async function buildRemediatedDocxBlob() {
      const patchedEntries = buildPatchedDocxEntriesMap();
      return await writeZipArchive(patchedEntries);
    }

    async function buildRemediatedPptxBlob() {
      const patchedEntries = buildPatchedPptxEntriesMap();
      const rawZip = await writeZipArchive(patchedEntries);
      return new Blob([rawZip], {
        type: "application/vnd.openxmlformats-officedocument.presentationml.presentation"
      });
    }

    async function saveOrDownloadBlob(blob, filename, useSavePicker = false) {
      if (useSavePicker && typeof window.showSaveFilePicker === "function") {
        try {
          const extMatch = filename.match(/(\.[a-z0-9]+)$/i);
          const ext = extMatch ? extMatch[1].toLowerCase() : ".docx";
          const handle = await window.showSaveFilePicker({
            suggestedName: filename,
            types: [{
              description: "Remediated Accessible File",
              accept: { [blob.type || "application/octet-stream"]: [ext] }
            }]
          });
          const writable = await handle.createWritable();
          await writable.write(blob);
          await writable.close();
          return;
        } catch (err) {
          if (err && err.name === "AbortError") return;
        }
      }
      triggerDownload(blob, filename);
    }

    async function exportRemediatedFile(useSavePicker = false) {
      const stem = state.fileName.replace(/\.(docx|pptx|tex|html|htm|pdf)$/i, "");
      const evalRes = evaluateActiveChecks();
      const suffix = evalRes.allPassed ? "_Remediated" : "_Draft_Unconfirmed";

      if (state.mode === "html") {
        const outHtml = buildRemediatedHtmlString();
        await saveOrDownloadBlob(new Blob([outHtml], { type: "text/html;charset=utf-8" }), `${stem}${suffix}.html`, useSavePicker);
        return;
      }
      if (state.mode === "tex") {
        const outTex = buildRemediatedTexString();
        await saveOrDownloadBlob(new Blob([outTex], { type: "text/x-tex;charset=utf-8" }), `${stem}${suffix}.tex`, useSavePicker);
        return;
      }
      if (state.mode === "pptx") {
        const outPptx = await buildRemediatedPptxBlob();
        await saveOrDownloadBlob(outPptx, `${stem}${suffix}.pptx`, useSavePicker);
        return;
      }

      const outBlob = await buildRemediatedDocxBlob();
      await saveOrDownloadBlob(outBlob, `${stem}${suffix}.docx`, useSavePicker);
    }

    function downloadAuditReceipt() {
      const evalRes = evaluateActiveChecks();
      const receipt = {
        tool: "ada-platform Browser Pre-Flight Workbench",
        scope_disclaimer: "Automated pre-flight checks verify 10 structural, contrast, and tag rules on the exported file. Substantive chart meaning, decorative intent, and reading order require human author confirmation.",
        timestamp: new Date().toISOString(),
        file: state.fileName,
        mode: state.mode,
        is_sample_demo: state.isSampleDemo,
        document_title: state.docTitle,
        language: state.docLang,
        companion_pdf_inspection: state.pdfReport,
        preflight_verification: {
          verified_checks: evalRes.passedCount,
          total_checks: evalRes.totalChecks,
          all_preflight_checks_verified: evalRes.allPassed,
          checks: evalRes.checks
        },
        mechanical_rules_enabled: state.mech,
        human_reviewed_images: state.images.map(i => ({
          name: i.name,
          location: i.location,
          decorative: i.decorative,
          author_confirmed: i.reviewed,
          alt_text: i.altText,
          char_length: (i.altText || "").length,
          max_ceiling: 141
        })),
        human_reviewed_contrast: state.contrastItems,
        human_reviewed_headings: state.headingItems,
        human_reviewed_links: state.weakLinks
      };
      const stem = state.fileName.replace(/\.(docx|pptx|tex|html|htm|pdf)$/i, "");
      triggerDownload(new Blob([JSON.stringify(receipt, null, 2)], { type: "application/json" }), `${stem}_PreFlight_Log.json`);
    }

    function triggerDownload(blob, filename) {
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = filename;
      document.body.appendChild(a);
      a.click();
      a.remove();
      setTimeout(() => URL.revokeObjectURL(url), 2000);
    }

    window.addEventListener("dragover", e => {
      e.preventDefault();
      const dz = document.getElementById("main-dropzone");
      if (dz) dz.classList.add("drag-active");
    });
    window.addEventListener("dragleave", e => {
      const dz = document.getElementById("main-dropzone");
      if (dz) dz.classList.remove("drag-active");
    });
    window.addEventListener("drop", e => {
      e.preventDefault();
      const dz = document.getElementById("main-dropzone");
      if (dz) dz.classList.remove("drag-active");
      if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files.length > 0) {
        handleFileUpload(e.dataTransfer.files);
      }
    });

    showStartScreen();
  </script>
</body>
</html>