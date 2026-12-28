---
{"title":"Your first check","description":"Follow a single Excel workbook from import to a saved decision. No manuscript or account is required.","weight":1,"chapter":true}
---

## Get the desktop preview

This website provides instructions and training files. Keep study materials on your computer. To request the 0.69.0 evaluation build, [contact Shen Lab](mailto:xiaotao.shen@ntu.edu.sg?subject=Evidentia%20preview). Include your operating system and processor. Please leave out manuscripts, data and participant identifiers.

- **Mac with Apple silicon** — Extract the mac-arm64 ZIP to a local folder. Keep Evidentia.app intact and open it in Finder.
- **Windows x64** — Extract the complete win-x64 ZIP. Open Evidentia.exe inside Evidentia-win-x64. Keep its resources and libraries alongside it. Physical Windows testing is still pending.
- Verify the package origin before opening. If the system blocks it, stop and contact your lab administrator. Keep security protections enabled.

The app starts in English. Choose **中文** at the top right to change language. You can disconnect from the network after downloading the examples.

## Create Practice-01

1. Download {{< file "original.xlsx" >}}. Keep the file unchanged. Open the desktop app.
2. Select **New audit**, enter **Practice-01** under **Project name** and choose **Choose folder**. Select a writable parent folder outside cloud sync. Click **Create project**.
3. Under **Upload files**, drop the workbook in **Source data** or use **Browse**. Choose **Main figure 1** beside the workbook. Leave all other slots empty.

{{< shot "files" "A named workbook is enough to start" >}}

## Run the checks

Select **Next**. Under **Analysis plan**, keep **Standard Scan**. Confirm that the workbook appears in the plan. Select **Run analysis** and wait for **Project dashboard**. If a check is incomplete, note the reason before interpreting the count.

{{< shot "plan" "Analysis plan for one workbook" >}}

## Save a decision

1. Expect three formula flags in this exercise. Select **Review pending flags** and open the broken reference at **Assay D4**. The formula reads `=#REF!+1`.
2. Choose **Open full evidence** to inspect the surrounding rows. Compare D3 and D5. The intended reference still needs a source.
3. Expand **Manual review**, enter a reviewer name, choose **Confirmed** for the broken reference, set impact according to the evidence, and enter a note such as “Assay D4 contains #REF!. Check the prior formula and downstream totals.” Click **Save review**. The queue may advance.
4. Review B5 and C7 using the [practice answers]({{< relref "practice" >}}). Select **Finish review** and inspect outstanding actions.

## Return to the project

Go to **Open project** and select the folder Practice-01 containing `evidentia.json`. Check the saved note at D4. A completed project opens from its saved results. To run the corrected version use a new project.
