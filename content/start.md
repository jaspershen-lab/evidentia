---
{"title":"Your first check","description":"Follow a single Excel workbook from import to a saved decision. No manuscript or account is required.","weight":1,"chapter":true}
---

## Download Evidentia

{{< packages >}}

Choose the package for the computer you will use. The ZIP contains the app and its runtime. No separate Python, R or AI account is required for the built-in checks. GitHub’s automatic **Source code** archives contain this website.

- **Mac** — Open the Apple menu and select **About This Mac**. Choose the Mac download if **Chip** shows an Apple M-series chip. This release has no Intel Mac package.
- **Windows** — Check **Settings → System → About → System type**. Choose Windows for an x64-based processor with 64-bit Windows. We have no native Windows ARM or 32-bit package in this release.

## Verify your download

Before extracting, open Terminal or PowerShell in the folder containing the ZIP. Run the command for your system only. If your browser renamed or automatically extracted the download, keep the original ZIP and use its actual filename.

{{< verify >}}

Compare all 64 characters, ignoring letter case. A match checks the file against this publication. It does not authenticate the developer. If the values differ, leave the file unopened and download a fresh copy from the linked release.

## Install on macOS

1. Double-click the verified mac-arm64 ZIP in Finder. Extract to a local folder outside iCloud Drive and other synced folders. Sync software can add metadata that interferes with signature checks.
2. Move **Evidentia.app** to **Applications**. Keep the app bundle intact. Open it from Finder.
3. This preview uses an ad hoc signature and has no Apple notarization. macOS may prevent it from opening. If that happens, keep the security settings in place and ask your administrator or [Shen Lab](mailto:xiaotao.shen@ntu.edu.sg) for help.

## Install on Windows

1. Right-click the verified win-x64 ZIP and choose **Extract All**. Use a local folder you can write to, outside cloud sync.
2. Open the extracted **Evidentia-win-x64** folder. Keep the resources, libraries and executable together. Double-click **Evidentia.exe**. Running from the compressed view can leave the runtime unavailable.
3. This build is unsigned. If Windows or an institutional policy blocks it, stop and contact your administrator. The archive and executable architecture have been checked. Testing on a physical Windows PC is pending.

## First launch and updates

Check the preview version in the app window. English is the default. Select **中文** at the top right to switch. Download the workbook below before going offline. Keep research data in an approved local project folder separate from the application.

Before updating, quit Evidentia and back up complete project folders. Keep the previous version until you have tested the new build with a practice file. Extract a clean copy for each version. Never merge two application folders. Use **Open project** on a backup copy to verify access to prior results. To uninstall, remove only the application or extracted program folder, preserving your projects and exported reports.

For help, include the version, operating system, processor and exact error message. Redact private paths and omit manuscripts, data and identifiers.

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
