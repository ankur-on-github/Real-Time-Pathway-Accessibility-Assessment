# M12.8 · Private recording and submission checklist

1. In the [12-slide review](review.md), fill in the registration number and course slot and replace the photo placeholder. Keep all personal files outside version control.
2. Rehearse with the speaker notes. Record 4–5 minutes with your face clearly visible the entire time. Avoid covering the results table. Check sound, framing and timing in playback.
3. Upload to Google Drive and select **Anyone with the link – Viewer**, following the written assignment. Check playback in a signed-out browser window. Verify that the link opens the intended video.
4. Insert the actual hyperlink on slide 1. Export all 12 slides to one PDF. Confirm the link survived export by clicking it in the PDF. Check slide 2 and the references at full zoom.
5. Run the optional checks below. After reviewing the PDF, upload it to the correct Teams assignment and verify the submitted document and receipt.

## Optional local checks

Use the project Python environment with OpenCV and PyMuPDF (`python -m pip install PyMuPDF` if needed). From the project root run

```powershell
python check_review.py "results/M12/recording.mp4" "results/M12/Review-1.pdf"
```

The tool checks approximate duration from frame count and frame rate, page count and a clickable Drive file URL on page one. It does not send data, print the URL, test access, check audio or identify faces. Variable frame rates can affect duration estimates. Verify in a player. Nonstandard Drive link formats may require manual review. Nothing here submits the assignment.
