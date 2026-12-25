# SANSMARK 工具

網址：https://mark70321.github.io/sansmark-tools/

- `studio.html` 影像工作室（GPT／Gemini：情境照、種草組圖、換衣服、商品靜物、局部重修）
- `pipeline.html` 舊版模特產線（只支援 Gemini，備用）
- `grade.html` 調色工具（實拍照套品牌色調，不經 AI）
- `gemini-prompts.txt` Gemini App 定調用的完整指令

## 包款庫

所有包款都在 `bags.json`，照片放在 `bags/<編號>/`。
在模特產線最上面的「包款」選單選一款，照片、細節、尺寸會自動帶入。

### 上新款要準備
1. 實拍照：第 1 張正面全身，其他是細節特寫（五金一定要有）
2. 尺寸：長 × 高 × 寬（公分）
3. 包款庫欄位：`roles` 標明每張照片是 whole／buckle／strapPlain（肩帶素面端）／strapAdjust（肩帶調節端）／back／worn（真人斜背，只看肩帶走向），`wear` 寫跨左肩、右肩時胸前看得到什麼，`still` 寫商品靜物時肩帶要注意的事，`scale` 寫背在身上時包跟人的大小比例，`check2` 是雙人照最後的大小和扣環檢查；`roles` 的 sizeM／sizeF／sizeC 是雙人照用的「背在身上的正確大小」參考圖，`en` 是英文規格，`checks` 是驗收清單
4. 規格：皮種、顏色、開口方式、口袋、肩帶、五金樣式與顏色

交給 Claude 加進包款庫後，重新整理網頁就能選到。

## 注意
- API key 只存在你自己的瀏覽器，不在這個 repo 裡，也不要貼進任何檔案。
- `src/` 是給 Claude 改工具用的原始檔，`studio.html`、`pipeline.html` 由 `src/build.py` 產生。
