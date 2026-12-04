# How to Check and Fix Document Accessibility

This free tool helps you make Word documents, slide decks, web pages, and LaTeX files easy for everyone to read, including people who use screen-reader software. It runs privately inside your web browser, so you do not need to install any software and your files never leave your computer.

- **Open the Live Tool:** [https://dphdame.github.io/ada-platform/](https://dphdame.github.io/ada-platform/)
- **Download Word Version of This Guide:** [ADA_Workbench_User_Guide.docx](./ADA_Workbench_User_Guide.docx)
- **GitHub Repository:** [@dphdame/ada-platform](https://github.com/dphdame/ada-platform)

---

## Step 1: Drop Your File into the Box

When you open the tool, you will see a clean start screen with a drop box in the middle. Drag your file from your computer into that box, or click **Choose a File** to pick it from a folder. Because the tool checks your file inside your browser, it shows you every issue in less than a second.

![Start screen showing the drag-and-drop box, Choose a File button, and three example file links.](images/start_screen.png)

Use the right file type so the tool can save your fixes permanently:

| What You Made | File to Drop Here | What Happens Next |
| :--- | :--- | :--- |
| **Word Document** | `.docx` file | Download your fixed `.docx` file when done. |
| **Canva Design or Slides** | Export from Canva as `.pptx`, then drop `.pptx` here | Fix it here, download `.pptx`, then **Save As → PDF** in PowerPoint. |
| **Web Page** | `.html` file | Download your fixed `.html` file for your website. |
| **LaTeX Paper** | `.tex` file (plus optional `.pdf`) | Download fixed `.tex`, then recompile in Overleaf or LuaLaTeX. |

**Why Canva users should export `.pptx` first:** If you made a poster, flyer, or slide deck in Canva, do not export a PDF directly from Canva. Canva PDFs often split icons into dozens of untagged shapes and miss language tags. Instead, click **Share → Download** and choose **Microsoft PowerPoint (`.pptx`)** in Canva. When you drop that `.pptx` file into this tool, you can fix everything cleanly and then save a tagged PDF from PowerPoint.

---

## Step 2: Review Each Item and Pick Your Fixes

After you drop your file, the tool fixes four technical rules automatically in the background: it matches the document title to your main heading, adds the `en-US` language tag so screen readers pronounce words correctly, marks the top row of tables as headers, fills empty table cells with `NA`, and left-aligns stretched paragraphs. Next, it lists only the items that need your judgment because a computer cannot guess what a chart means.

![Review screen listing four items with Accept Suggestion buttons and a bottom Download bar.](images/review_before_accept.png)

Walk down the list from Item `01` to the bottom:

1. **Images and charts:** A screen reader reads image descriptions out loud to people who cannot see the chart or photo. Write one short sentence (`141` characters or less) that tells the reader what the picture shows, or click **Accept Suggestion** if a draft is shown. Do not start with *"Image of"* or *"Chart of"* because the screen reader already says *"Graphic."* If an image is only a divider line or decoration, check **Mark decorative** so the screen reader skips it. If every picture in your file is decorative, check **Mark all images as decorative** at the top of the list to hide all image boxes at once.
2. **Hard-to-read text contrast:** Pale text on a bright background is hard for people with low vision to read. Click one of the darker approved swatches shown in the row, each labeled with its contrast score.
3. **Section headings:** Screen-reader users jump from section to section using real headings, not big bold text. Click **Heading 2 (Suggested)** when a short bold line is acting as a section title.
4. **Web links:** Screen readers often list all web links by themselves, so *"click here"* does not tell anyone where the link goes. Type the name of the page or click **Accept Suggestion**.

---

## Step 3: Download Your Corrected Document

When you reach the bottom of the list, you can click **Accept All Suggested Fixes** if you want the tool to fill in any remaining suggestions, and then click **Download Corrected Document**. Your original file stays untouched. The tool saves a new copy to your `Downloads` folder with `_Remediated` at the end of its name.

![Completed review screen showing Accepted badges on every item and the green Download Corrected Document button.](images/review_after_accept.png)

---

## Questions or Feedback?

If you have questions or spot a bug, email **[hello@tooearlytosay.com](mailto:hello@tooearlytosay.com)** or open an issue on GitHub at **[@dphdame/ada-platform](https://github.com/dphdame/ada-platform)**.
