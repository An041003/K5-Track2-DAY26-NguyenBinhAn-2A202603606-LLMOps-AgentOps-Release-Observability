# Báo cáo cá nhân · Day26 — NguyenBinhAn-2A202603606

> **Gói nộp đã công khai trên main.** CP0–CP5, B1/B2 đã chạy với log/evidence thật: 4 trace ADK, 330 trace eval được đối chiếu server, 31 report eval khớp và 51 tests PASS. PR #3 xanh đã merge; PR #4 cho đúng hotfix UTF-8 có workflow đỏ thật và không merge. Production cuối là registry v4 (thiết kế v2 đã sửa UTF-8). Chưa xác nhận nộp LMS và không tự nhận điểm chính thức.

## 1. Thông tin, nguồn số liệu và trạng thái nộp

- Học viên: Nguyễn Bình An; MSSV `2A202603606`, cố định trong student.yaml. Email chưa cung cấp, không tự điền thông tin cá nhân.
- [Repository Public](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability), nhánh mặc định `main`. Gói nộp cần thiết được học viên cho phép công khai; dump API thô, .env và profile browser giữ local.
- Commit code/evidence đã push và xác minh trên main: [ed2101c7431c0a621a7d1e7a8874032a01ee71ef](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/commit/ed2101c7431c0a621a7d1e7a8874032a01ee71ef). Báo cáo này được cập nhật trong commit riêng sau đó.
- Windows, Python 3.12.10; google-adk 2.16.1, Langfuse 4.18.0, OpenInference Google ADK 1.1.12, pytest 9.2.0.
- Main dataset `ds-1d33811d10`, peak eval `ds-06dc52f619`; mỗi eval đầy đủ dùng 20 ticket theo MSSV. Chi phí/latency trong bảng là **mô phỏng của mock LLM đề bài**, không phải đo latency Gemini. Thời gian span UI là thời gian thực chạy mô phỏng, khác p95 mô phỏng trong report.
- MSSV cố định chọn lại cùng ticket/hotfix; random seed theo ticket giúp coach đối chiếu cùng bundle. Codex hỗ trợ thao tác và phân tích; không gán cho học viên trải nghiệm hay tự đánh giá cá nhân chưa xác nhận.

| Checkpoint | Kết quả thực tế local | Artifact chính |
|---|---|---|
| CP0 | Python/MSSV, cả Langfuse và Gemini xác thực; dependencies hợp lệ | service-check-live-02.txt; pytest-full-live-02.txt |
| CP1 | Đủ 4 trace thật; tool/tag/metadata/state/token/score đúng; đã chụp UI | bảng trace và ảnh ở mục 3 |
| CP2 | Digest, baseline n20 có trace; field priority yếu nhất; 2 trace lỗi; bất biến version bị CLI chặn | baseline report; ảnh filter/version và T003/T007 |
| CP3 | INCONCLUSIVE với n10, FAIL với temperature1.0, đủ 5 check | gate-*-traced-01.json/txt |
| CP4 | PR3 xanh đã merge; CI local PASS; PAUSED rồi PROMOTED có trace; candidate UTF-8 được cấp registry v4 | `rel-bf9dc228fc`, `rel-19e30ba38c` |
| CP5 | PR4 có workflow đỏ thật, không merge; CI local FAIL; BLOCKED, override, quan sát lỗi rồi rollback về v4, tất cả eval có trace | `rel-a0a80872d5`, `rel-b676518177`, `rel-d6b5270d39` |
| B1 | 3 test riêng; router gán lại cohort bị 2 test phát hiện | b1-mutation-live-02.txt; test_my_canary.py |
| B2 | PSI 0.6219→drift; eval peak cùng stable UTF-8 có trace | b2-utf8-drift-live-02.txt; eval-v4-utf8-peak-live-02.json |
| Kiểm thử | 51 passed; 31 report khớp; 5 digest khớp; 29 file cấm sửa giữ nguyên | artifact-verification-full-live-02.txt; pytest-full-live-02.txt |

GitHub đã hoàn tất phần kỹ thuật: PR #3 merge; PR #4 chứng minh gate chặn hotfix UTF-8; gói report/registry/audit/ảnh đã có trên main. Các check dẫn dưới đây dùng workflow_dispatch; chưa quan sát được run pull_request tự động. Phần còn lại là học viên đọc/giải thích bài và tự nộp link LMS.

## 2. Quy tắc bất biến và số version sau các lần thử

Không sửa v1, không sửa bundle đã đăng ký, không reset registry để xóa lần thử lỗi. Bản v2 đầu có lỗi mất dấu khi Codex ghi qua pipe PowerShell; mock vẫn nhận rule marker, nhưng prompt không phù hợp để coi là bản hoàn thiện cho LLM thật. Đã tạo **bundle UTF-8 mới**, giữ nguyên v2 cũ và lịch sử. Vì registry đã có 1–3, stable mới là **registry v4** và hotfix mới là **registry v5**.

| Registry version | Bundle thật | Digest | Langfuse Prompt version |
|---|---|---|---|
| 1 | `release/bundles/v1.yaml` | `sha256:417e8368e80dc27a` | không mirror ở lượt cũ |
| 2 | `release/bundles/v2.yaml` | `sha256:46305ba1105c65db` | không mirror ở lượt cũ |
| 3 | `release/bundles/v3-hotfix.yaml` | `sha256:36f74eee7db50f9e` | không mirror ở lượt cũ |
| 4 | `release/bundles/v2-utf8.yaml` | `sha256:8e381a270299917b` | 1 |
| 5 | `release/bundles/v3-hotfix-utf8.yaml` | `sha256:3f9aee230e440f3b` | 2 |

Nhãn production local cuối trỏ registry v4, file `v2-utf8.yaml`, digest `sha256:8e381a270299917b`. Đây là bản sửa của thiết kế v2 trong đề; số registry khác ví dụ 2/3 vì bảo toàn lịch sử đã có. Không sửa JSON để đổi số 4 thành 2. Local registry version và Langfuse Prompt version là hai không gian đánh số, được ánh xạ ở bảng trên.

## 3. CP0–CP1 — Cấu hình và bốn trace ADK

Đã tạo venv/cài requirements; `pip check` không báo dependency hỏng. Trước tích hợp có 9 lỗi TODO ở test starter. Sau tích hợp và kiểm thử cuối: **51 passed** ([log](../../submission/evidence/pytest-full-live-02.txt)). .env và profile browser nằm ngoài Git.

Tên model `gemini-3.1-flash` trong cấu hình mới bị API trả 404. Danh sách model của chính key xác nhận `gemini-3.1-flash-lite` hợp lệ; chỉ sửa GEMINI_MODEL cục bộ, giữ key. [Xác thực hai dịch vụ](../../submission/evidence/service-check-live-02.txt) và [lần CP1 live](../../submission/evidence/cp1-live-01.txt) đều thành công; không gặp 429/503 trong lần chạy này.

| Ví dụ | Trace ID thật | Bằng chứng UI |
|---|---|---|
| Tool hello | `a044f973647a36aa63d4263ca959b477` | [tree có say_hello](../../submission/evidence/langfuse-cp1-example1.png) |
| Named trace | `ab0790350d77bbd2258667db725e799e` | [tags + metadata](../../submission/evidence/langfuse-cp1-example2-metadata.png), [trace attributes](../../submission/evidence/langfuse-cp1-example2-trace-attributes.png) |
| Researcher → writer | `9c417cd45546aa3c59dcfabb848ea1de` | [hai agent](../../submission/evidence/langfuse-cp1-example3-pipeline.png), [writer input và 147 tokens](../../submission/evidence/langfuse-cp1-example3-writer-tokens.png) |
| Feedback score | `fb2095aa316dbdfa90a13c35232c6034` | [user-feedback=1 và comment](../../submission/evidence/langfuse-cp1-example4-score.png) |

Server xác nhận say_hello, trace_name hello-agent-request, tags google-adk/cookbook, metadata example=named-trace. Output researcher được chèn nguyên vào system_instruction của writer; generation researcher có 20 input/54 output tokens, writer có 117 input/30 output tokens. Score là NUMERIC 1, comment The answer was helpful., subject đúng trace adk-request. Log đối chiếu API chi tiết giữ local; bằng chứng công khai là bốn trace ID và ảnh UI trong bảng trên.

Vì sao dùng run_async: runner.run() chạy agent trên worker thread; OTel context từ propagate_attributes không tự đi theo. run_async() giữ context hiện tại. Trong dữ liệu riêng, Example 1 giữ tên invocation mặc định; Example 2 có hello-agent-request và attributes trên cả 5 observations, đúng khác biệt cần quan sát.

Ảnh là chụp browser Langfuse đã đăng nhập thủ công; không dựng UI. Dump API đã che key chỉ giữ local, không đưa vào gói công khai. Đọc score v2 trả 410 nên verifier chuyển sang Scores API v3, không sửa script ADK của lab. [Danh mục ảnh thật và SHA256](../../submission/evidence/LIVE_SCREENSHOTS.md).

## 4. CP2 — Digest và baseline thực tế

Digest v1 `sha256:417e8368e80dc27a` chỉ dùng model/params/prompt/tools có mặt trong bundle. JSON canonical sắp xếp cả key lồng nhau, UTF-8; name/description/commit_message không quyết định hành vi nên bị loại. Đổi một pinned field đổi digest, thứ tự key không đổi digest.

[Baseline có trace](../../submission/reports/eval-v1-baseline-traced-01.json): n20, chấm20, coverage1.0. Priority là field yếu nhất: 0.55, sai9/20. Category1.0, escalate0.75.

| Ticket | Lỗi v1 | Trace ID | Ảnh thật |
|---|---|---|---|
| T003, khách VIP giao trễ | gold P1, output P3 | `25ca5e5eb2606cd5cafe3dc2660a49f6` | [T003 v1](../../submission/evidence/langfuse-cp2-v1-T003.png) |
| T007, hàng hỏng 11.500.000 đồng | gold P1, output P2 | `3bdf2b51ffb350a7a07c68ef51ab8700` | [T007 v1](../../submission/evidence/langfuse-cp2-v1-T007.png) |

[Ảnh lọc version v1](../../submission/evidence/langfuse-cp2-v1-version-filter.png) có query version:v1-417e8368. UI có 30 root vì gồm baseline20 và trial limit10; không coi 30 là n của baseline20.

Đã chạy guard bất biến trong **bản sao cô lập**: đổi temperature v1 0.2→0.3 rồi gọi CLI eval production. CLI từ chối digest sha256:f749318531a3be89 khác digest đã đăng ký. Khôi phục bản sao; file v1 thật chưa từng bị chỉnh. [Log CLI thực](../../submission/evidence/cp2-immutability-cli-full-live-02.txt). Version phải bất biến để rollback khôi phục đúng hành vi; muốn thay đổi phải tạo bundle/version mới.

## 5. CP3 — Gate theo bằng chứng

- [Trial n10 có trace](../../submission/reports/eval-v1-limit10-traced-01.json) → INCONCLUSIVE, exit2 vì n10<min_samples15; [log](../../submission/evidence/gate-inconclusive-traced-01.txt).
- [Trial temperature1.0](../../submission/reports/eval-temperature-traced-01.json) từ scratch/v1-temp.yaml → FAIL, exit1: score0.633333, drop0.133334>0.02, trong khi JSON1/tool_error0 và p95/cost ratio1; [log](../../submission/evidence/gate-temperature-traced-01.txt).

INCONCLUSIVE là chưa đủ căn cứ; FAIL là đủ căn cứ và có vi phạm. Cả hai không được coi là PASS. Kiểm cả baseline/candidate: key phải có và khác None, n≥15, coverage≥0.9, mẫu số baseline latency/cost dương. Sau đó tính đủ năm quality checks, không dừng ở lỗi đầu. So score drop với baseline bắt được giảm chất lượng dù JSON/tool vẫn trên ngưỡng tuyệt đối, như trial temperature của chính bộ ticket này.

## 6. CP4 — Candidate, gate và phát hành có trace

V1 thiếu luật rõ P1/P2/P3 và escalate. Thiết kế v2 có hỗ trợ Codex bổ sung: P1 cho VIP/nguy cơ truyền thông/hàng giá trị cao bị hỏng; P2 cho sự cố vận hành chưa thuộc P1; P3 cho câu hỏi thông tin chung. Escalate theo tín hiệu cần chuyển cấp. Giữ logix-mini, temperature0.2, max_tokens256, tool lookup_order(order_id), JSON. Đây là đề xuất lab dựa trên ticket/gold quan sát được, không phải policy doanh nghiệp đã được xác nhận.

| Metric | V1 baseline | UTF-8 stable (registry v4) | Hotfix (registry v5) |
|---|---:|---:|---:|
| score | 0.766667 | 0.933333 | 0.000000 |
| category accuracy | 1.00 | 1.00 | 0.00 |
| priority accuracy | 0.55 | 0.90 | 0.00 |
| escalate accuracy | 0.75 | 0.90 | 0.00 |
| JSON valid | 1.00 | 1.00 | 0.00 |
| tool error | 0.00 | 0.00 | 0.00 |
| p95 mô phỏng ms | 1057.2 | 1106.4 | 980.4 |
| cost/item mô phỏng USD | 0.000064 | 0.000083 | 0.000070 |

So v1, priority tăng35 điểm %, escalate tăng15 điểm %, score tăng16.6666 điểm %. P95 +49.2ms, ratio1.0465≤1.3; cost +0.000019USD/item, ratio1.296875≤2.0. Gate phát hành **bản sửa UTF-8** so với production v2 cũ: metric đã cùng0.933333 nên score_drop0, p95/cost ratio1.0. Bản sửa làm đúng Unicode, không tự nhận có cải thiện metric ngoài kết quả thực tế.

Lượt pause `rel-bf9dc228fc` có judge timeout0.3; baseline/candidate đều coverage0.7 (14/20)<0.9 nên PAUSED, production giữv2. Lượt promote `rel-19e30ba38c` chấm đủ20/20, PASS, production sangv4. Hai bộ report thật đều traced=true, mọi trace ID được đọc lại trên server. [Pause](../../submission/evidence/cp4-utf8-paused-live-02.txt), [promote](../../submission/evidence/cp4-utf8-promoted-live-02.txt).

So cùng ticket: v1 T003 trace `25ca5e5eb2606cd5cafe3dc2660a49f6` → stable T003 `f6d22d4658762f623b4d14288b4a0b6c`; [ảnh trước](../../submission/evidence/langfuse-cp2-v1-T003.png), [ảnh sau](../../submission/evidence/langfuse-cp4-utf8-T003.png). T007 stable trace `519540c112670b9636bdfd4b58a9433a`; [ảnh sau](../../submission/evidence/langfuse-cp4-utf8-T007.png).

[PR #3](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/pull/3) chứa đúng candidate UTF-8; [workflow thật PASS](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/actions/runs/48957127613), SHA9ce78647587cbe9d1c9ac87c7c169e820f331de8. Check_run_id150577636035 được GitHub trả về và [ảnh trang Checks thật](../../submission/evidence/pr3-actual-check-green.png). Run được khởi chạy bằng workflow_dispatch, không giả là một event pull_request tự động. GraphQL rollup từng không hiện check; direct check URL hiển thị gate succeeded. Không tạo status/check bằng tay.

PR #3 đã merge vào main tại [e815f9ed421bfb5d6d6d5b9233c210a413f6ec19](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/commit/e815f9ed421bfb5d6d6d5b9233c210a413f6ec19), sau khi xác minh đúng head/check PASS. [Ảnh trạng thái merged](../../submission/evidence/pr3-merged-publication.png), [metadata GitHub](../../submission/evidence/pr-3-publication-metadata.json). PR #1 của v2 trước cũng đã merge. Local promotion v4 và Git merge là hai thao tác riêng.

## 7. CP5 — Incident có trace, override và rollback

Đây là mô phỏng lab, ticket `INC-D26-UTF8-02`, không phải sự cố doanh nghiệp thật. New hotfix được hàm make_fault và save_bundle gốc sinh từ stable v4, tại **v3-hotfix-utf8.yaml** để không đè v3-hotfix.yaml đã đăng ký. [Log provenance](../../submission/evidence/hotfix-utf8-generation-live-02.txt); đã tính lại make_fault(stable,MSSV), dữ liệu khớp tuyệt đối.

[Diff](../../submission/evidence/cp5-utf8-diff-live-02.txt) chỉ max_tokens256→40; model/prompt/tools giữ nguyên. Nguyên nhân: budget output quá nhỏ làm chuỗi JSON bị cắt. 20/20 finish_reason=length, JSON0, score0. [Eval production sau override](../../submission/reports/eval-v5-after-override-live-02.json).

| Check gate hotfix | Giá trị | Policy | Kết quả |
|---|---:|---|---|
| json_valid_rate | 0.000000 | >= 0.95 | hỏng |
| tool_error_rate | 0.000000 | <= 0.05 | đạt |
| score_drop | 0.933333 | <= 0.02 | hỏng |
| p95_latency_ratio | 0.886117 | <= 1.3 | đạt |
| cost_ratio | 0.843373 | <= 2.0 | đạt |

Hai trace biểu hiện: T001 `2c693e62f5c7f17ca33f8ec325f4077a` ([ảnh](../../submission/evidence/langfuse-cp5-hotfix-utf8-T001.png)); T002 `75b43aba41a0a8f1866ff94f5c41c9a1` ([ảnh](../../submission/evidence/langfuse-cp5-hotfix-utf8-T002.png)). UI hiện warning JSON không hợp lệ (finish_reason=length), field_accuracy0/json_valid0 và output bị cắt; server output/digest/version khớp report.

| Giờ GMT+7 | Action | Release ID | Candidate registry version | Production sau xử lý |
|---|---|---|---:|---:|
| 12/12 17:58:47 | paused | `rel-bf9dc228fc` | 4 | 2 |
| 12/12 17:58:53 | promoted | `rel-19e30ba38c` | 4 | 4 |
| 12/12 17:59:41 | blocked | `rel-a0a80872d5` | 5 | 4 |
| 12/12 18:01:10 | override-promoted | `rel-b676518177` | 5 | 5 |
| 12/12 18:01:16 | rolled-back | `rel-d6b5270d39` | 4 | 4 |

Hotfix bị BLOCKED `rel-a0a80872d5`. Override hợp lệ có reason `LAB SIMULATION: demonstrate truncated output regression with traced hotfix and immediate rollback`, ticket INC-D26-UTF8-02; action override-promoted `rel-b676518177`. Sau đó eval --label production thấy regression thật trên Langfuse, rồi rollback --to-version4 với reason `LAB SIMULATION: restore UTF-8 stable bundle after max_tokens=40 truncation`, cùng ticket.

[Audit append-only](../../release/audit_log.jsonl) giữ nguyên5 dòng cũ và thêm5 dòng mới; không sửa tay report/registry/audit. Elapsed subprocess and log capture: 2.083064 seconds. Số này gồm interpreter và mirror label Langfuse, không phải benchmark redeploy. Rollback chỉ dời label về bundle có sẵn, cần registry, bundle đúng digest, quyền thao tác, reason/ticket; không build/deploy lại code.

[Ảnh nhãn production thật sau rollback](../../submission/evidence/langfuse-cp5-rollback-production-label.png) và [config stable](../../submission/evidence/langfuse-cp5-rollback-stable-config.png) hiện prompt version1 mang label production, commit message v4, max_tokens256 và digest8e381a270299917b; prompt version2 của hotfix không còn production. Ảnh này minh họa mapping Local Registry4 → Langfuse Prompt1 ở mục2, không đổi số version trên UI.

Nếu policy chỉ có các ngưỡng tuyệt đối hiện tại, **vẫn bắt được lỗi này** vì JSON0<0.95. Score drop0.933333>0.02 bổ sung bằng chứng. Trial temperature ở CP3 minh họa tình huống JSON/tool vẫn đạt nhưng score drop hỏng. Không kết luận sai rằng mọi lỗi chỉ được bắt bởi ngưỡng tương đối.

[PR #2](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/pull/2) giữ hồ sơ đỏ của hotfix cũ registry v3, không merge và không gán cho digest UTF-8 mới. Hotfix UTF-8 registry v5 có [PR #4 riêng](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/pull/4), head `6253beb818e3b13680233a8e3bef8646e3768114`, [workflow thật FAIL](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/actions/runs/48971346225), check_run_id `150622673377`. [Ảnh PR đỏ đúng candidate](../../submission/evidence/pr4-actual-check-red.png), [metadata run](../../submission/evidence/actions-hotfix-utf8-red.json), [log đầy đủ](../../submission/evidence/actions-hotfix-utf8-red.log). Run workflow_dispatch kiểm chứng 51 pytest PASS, baseline v4 score0.933333 so candidate digest3f9aee score0; gate FAIL vì JSON0 và score_drop0.933333. PR #4 giữ không merge. File hotfix vẫn được lưu riêng trên main như artifact sự cố theo SUBMISSION, production giữ v4; đây không phải phát hành hotfix.

Đề xuất kiểm soát override: phê duyệt độc lập, reason/ticket bắt buộc, giới hạn thời gian/phạm vi, giám sát sau override, tiêu chí rollback. Đây là đề xuất chưa triển khai trong tổ chức thật. Phòng ngừa: review max_tokens, kiểm JSON/finish_reason và score drop, không coi latency/cost thấp do output bị cắt là cải tiến.

## 8. B1 — Canary sticky

Ba test riêng kiểm stable giữ cohort khi ramp5%→25%→50%; abort trả drain sắp xếp, giữ canary đang mở nhưng session mới vềstable; biên bucket=percent và tái gán sau end_session. Hash ổn định chỉ giữ bucket, không giữ kết quả so với ngưỡng percent mới; phải lưu assignment đến khi đóngsession.

Mutation cô lập trong bộ nhớ dùng router gán lại mỗi lượt gây2 test FAIL,1 PASS đúng dự kiến; source thật không bị sửa và pytest thật vẫn51 PASS. [Log mutation](../../submission/evidence/b1-mutation-live-02.txt). Test có hỗ trợ AI; học viên cần hiểu/giải thích trước khi nộp.

## 9. B2 — Drift đầu vào

PSI **0.6219→drift** ([log](../../submission/evidence/b2-utf8-drift-live-02.txt)). Lệnh drift so20 ticket main theo MSSV với toàn bộ peak; report eval peak chỉ chọn20 theo MSSV, không đồng nhất hai phạm vi.

| Metric cùng stable UTF-8 v4 | main | peak |
|---|---:|---:|
| score | 0.933333 | 0.833333 |
| category accuracy | 1.00 | 0.75 |
| priority accuracy | 0.90 | 0.85 |
| escalate accuracy | 0.90 | 0.90 |
| JSON valid | 1.00 | 0.95 |
| p95 mô phỏng ms | 1106.4 | 1115.0 |
| cost/item mô phỏng USD | 0.000083 | 0.000083 |

[Report peak có trace](../../submission/reports/eval-v4-utf8-peak-live-02.json). Cùng bundle vẫn đổi metric khi phân phối/mẫu thay đổi; PSI đo input lệch, không tự chứng minh model lỗi. Đề xuất watch từ0.1 và điều tra khi>0.2, kèm đủ mẫu/nhiều cửa sổ và metric chất lượng; cần backtest traffic thật trước khi chọn cỡ mẫu/cửa sổ production. Chưa có dữ liệu để tự nhận đã hiệu chỉnh báo động giả ngoài thực tế.

## 10. Kiểm chứng, khó khăn thực tế và giới hạn

- [31 report eval khớp](../../submission/evidence/artifact-verification-full-live-02.txt): metrics, output/correctness/cost/latency tính lại từ evaluator gốc;5 digest registry khớp,10 audit row nhất quán;29 file cấm sửa giữ nguyên hash.
- Đã đối chiếu330 trace eval và4 trace ADK trên server ở giai đoạn local. Dump và log API đối chiếu giữ riêng local; gói công khai dùng trace ID trong report CLI và ảnh Langfuse để coach kiểm tra, không dẫn liên kết tới file riêng tư.
- [51 tests PASS](../../submission/evidence/pytest-full-live-02.txt), pip check OK. Không biết kết quả test ẩn và không coi đây là chứng nhận điểm của coach.
- Khó khăn thực: py launcher không liệt kê Python nhưng interpreter3.12.10 chạy được; model sai tên404 được sửa theo API list; Scores v2 bị410 chuyển sangv3; encoding PowerShell được sửa bằng bundle mới, không chỉnh ngược version. Không bịa lỗi quota hoặc outage chưa quan sát.
- Ảnh chụp trang Langfuse/GitHub thật bằng browser, không dựng DOM/màu check. Metadata column được ẩn bằng menu Columns thông thường khi chụp bảng để tránh hiển thị key; ảnh không bị vẽ/sửa số. Dump API redacted chỉ che key và giữ local.
- Đã kiểm tra19 ảnh trong LIVE_SCREENSHOTS.md:17 ảnh checkpoint/check gốc, thêm ảnh check đỏ đúng hotfix UTF-8 PR4 và trạng thái merged PR3. Mỗi ảnh có dimensions và SHA256.
- .env, key, profile browser và dump API thô không công khai. Gói nộp đi từ nhánh sạch dựa trên main; không push các commit local chứa dump API. Phạm vi công khai gồm ticket giả lập/output/trace ID trong report CLI, registry/audit, ảnh và báo cáo đã được học viên cho phép.

[Kiểm chứng lại gói xuất bản](../../submission/evidence/publication-artifact-verification.txt):31 report eval khớp,5 digest đúng,10 audit row nhất quán,29 file được bảo vệ nguyên vẹn. Không chạy lại CP1 hoặc tạo thêm trace để xuất bản.

## 11. Đối chiếu rubric và phần học viên trực tiếp xác nhận

| Nhóm | Bằng chứng kỹ thuật hiện có | Điều kiện còn lại ngoài chạy local |
|---|---|---|
| C1 |4 trace đúng, ảnh UI, giải thích context với dữ liệu riêng|Học viên đọc/giải thích|
| C2 |Digest tests, registry, baseline có trace,2 lỗi+ảnh, guard bất biến; đã công khai artifact|Học viên đọc/giải thích|
| C3 |Gate tests,2 trial cótrace, giải thích bằng metric riêng|Học viên hiểu test/thuật toán|
| C4 |Source UTF-8, PR3 check xanh thật và đã merge, pause/promote có trace, ảnh cùng ticket|Manual trigger được ghi rõ; chưa chứng minh tự chạy pull_request|
| C5 |Hotfix do hàm gốc sinh; PR4 đỏ đúng UTF-8; blocked/override/rollback có trace;2 ảnh lỗi, timeline|PR2 và PR4 không merge; production cuối v4|
| C6 |Tên repo/report đúng; đủ artifact trên main; gói công khai đã được duyệt|Học viên đọc/xác nhận phần cá nhân và nộp link LMS|
| B1/B2 |Test sticky/mutation và PSI/peak cótrace|Học viên hiểu và giải thích|

Không tự chấm100/100 hay khẳng định đã nộp LMS. Phần trải nghiệm cá nhân, điều học viên thấy khó nhất và tự chấm cần chính học viên đọc/xác nhận; không bịa lịch sử cá nhân. Nhận xét kỹ thuật có thể rút ra từ evidence: thiếu bằng chứng phải dừng gate; version bất biến cả khi sửa lỗi thao tác; output bị cắt làm cost/latency trông tốt trong khi chất lượng bằng0.

## 12. Tham khảo và hỗ trợ AI

- RULES.md, CHECKPOINTS.md, RUBRIC.md, SUBMISSION.md, docstring/source giảng viên. Reference pack do học viên cung cấp chỉ dùng để tích hợp hàm TODO, không xuất bản pack.
- [Langfuse ADK cookbook](https://langfuse.com/integrations/frameworks/google-adk), [Public API hiện hành](https://langfuse.com/docs/api-and-data-platform/features/public-api), [GitHub workflow events](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows).
- ChatGPT/Codex hỗ trợ đọc đề, code TODO, đề xuất thiết kế priority/escalate và sửa UTF-8, tests, CLI/CI, chạy dịch vụ, đối chiếu API, chụp ảnh và soạn báo cáo. Tất cả số liệu/trace/audit dẫn ở đây đến từ lần chạy thật; không thay dữ liệu hoặc sửa tay generated JSON.
