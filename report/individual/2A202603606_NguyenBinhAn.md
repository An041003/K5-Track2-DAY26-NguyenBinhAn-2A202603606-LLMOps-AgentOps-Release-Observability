# Báo cáo cá nhân · Day26 — NguyenBinhAn-2A202603606

> **Chưa đủ điều kiện nộp:** chức năng CP2–CP5, B1/B2 và Actions xanh/đỏ đã được chạy thật; CP1 và evidence Langfuse còn thiếu vì chưa có project/key. Tất cả report eval hiện ghi `traced=false`, `trace_id=null`; không coi chúng là evidence có trace. Không có trace ID, audit hoặc ảnh Langfuse được dựng giả.

| Hạng mục | Trạng thái đã kiểm chứng | Còn thiếu |
|---|---|---|
| CP0 | Python, MSSV, pytest; Gemini API xác thực | Langfuse project/key |
| CP1 | TODO và SDK/Workflow constructor đã kiểm tra | Chạy live, 4 trace/ảnh |
| CP2 | Digest, registry, baseline 20 ticket | Baseline có trace, 2 trace lỗi |
| CP3 | INCONCLUSIVE và FAIL đúng policy | Các lượt eval có trace |
| CP4 | PAUSED/PROMOTED; Actions dispatch xanh; PR #1 merged | Trace v1/v2, PR check tự động; phát hành bản UTF-8 |
| CP5 | BLOCKED/override/rollback; production cuối v2; PR #2 không merge; Actions đỏ | Hai trace biểu hiện lỗi, PR check tự động |
| B1 | Canary và 3 test; mutation bắt lỗi | Học viên đọc/giải thích test |
| B2 | PSI 0.6219; peak eval cùng v2 | Eval peak có trace |
| Kiểm thử/nộp | 51 tests pass; 14 report khớp; artifact đã push main | Tự đánh giá của học viên, evidence còn thiếu, tự nộp LMS |

## 1. Thông tin

- Nguyễn Bình An; MSSV `2A202603606`, trùng student.yaml. Email: chưa cung cấp.
- [Repository Public](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability).
- Commit code/evidence đã push và xác minh trước khi cập nhật báo cáo: [`d7938c28f2ae5a69a28478450a3007dea7df7f8d`](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/commit/d7938c28f2ae5a69a28478450a3007dea7df7f8d).
- Windows, Python 3.12.10; google-adk 2.16.1, Langfuse 4.18.0, OpenInference Google ADK 1.1.12, pytest 9.2.0.
- Main dataset `ds-1d33811d10`, peak eval `ds-06dc52f619`, mỗi eval lấy 20 ticket theo MSSV.
- MSSV cố định cho phép chọn lại cùng ticket/hotfix. Mock deterministic giúp so bundle trên cùng seed và coach tái lập report. Cost/latency là mô phỏng của lab, không phải benchmark Gemini.
- Codex thực hiện cài đặt, CLI/CI và hỗ trợ thiết kế, phân tích, báo cáo theo yêu cầu; không gán trải nghiệm hay lựa chọn cá nhân chưa được học viên xác nhận.

## 2. CP0–CP1 — Cấu hình và ADK

Đã tạo venv, cài requirements; pip check không báo dependency hỏng. Test starter ban đầu có 9 lỗi TODO; sau tích hợp, **51 passed** ([log](../../submission/evidence/pytest-final.txt)). Gemini key xác thực thành công với API model `models/gemini-3.5-flash` ([log dịch vụ](../../submission/evidence/service-check.txt)); chưa gọi generation CP1.

TODO 2–7 đã tích hợp tại đúng dòng được phép; đã kiểm tra import SDK và tạo Workflow `START → researcher → writer`. CP1 thực tế dừng vì thiếu `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY` ([log](../../submission/evidence/cp1-startup-blocked.txt)). Đây là thiếu cấu hình, không phải lỗi quota 429/503 đã quan sát.

Còn thiếu bốn trace/ảnh: Example 1 có tool say_hello; `hello-agent-request` có tags google-adk/cookbook và metadata example=named-trace; `research-pipeline` có hai agent/token; `adk-request` có score user-feedback=1. Chưa có trace ID nào để điền.

Theo cookbook, runner.run() chạy agent trên worker thread, khiến OTel context từ propagate_attributes không đi tới ADK spans; run_async() giữ execution trong async context hiện tại. Chưa có trace riêng để đối chiếu trực quan.

## 3. CP2 — Digest và baseline

V1 có digest `sha256:417e8368e80dc27a` ([registry CLI](../../release/registry.json), [log init](../../submission/evidence/cp2-init.txt)). Digest chỉ dùng các trường có mặt trong model/params/prompt/tools, chuẩn hóa JSON với key sắp xếp cả cấu trúc lồng nhau rồi băm UTF-8. Name/description/commit_message không quyết định hành vi nên không nằm trong digest.

| Metric | v1 baseline | v2 production |
|---|---:|---:|
| n / coverage | 20 / 1.0 | 20 / 1.0 |
| score | 0.766667 | 0.933333 |
| category accuracy | 1.00 | 1.00 |
| priority accuracy | 0.55 | 0.90 |
| escalate accuracy | 0.75 | 0.90 |
| JSON valid | 1.00 | 1.00 |
| tool error | 0.00 | 0.00 |
| p95 mô phỏng | 1057.2 ms | 1106.4 ms |
| cost/item mô phỏng | 0.000064 USD | 0.000083 USD |

[Report v1](../../submission/reports/eval-v1-baseline-offline.json), [report v2](../../submission/reports/eval-v2-production-offline.json). Priority yếu nhất, sai 9/20 ticket: T003 (VIP giao trễ) gold P1 nhưng v1 trả P3; T007 (hàng hỏng 11.500.000 đồng) gold P1 nhưng v1 trả P2. Trace ID đều null, chưa đáp ứng hai trace minh họa.

Đã kiểm chứng bất biến trong bản sao cô lập: đổi temperature v1 0.2→0.3 rồi eval production, CLI từ chối digest `sha256:f749318531a3be89` khác digest đã đăng ký. Khôi phục bản sao; v1 của checkout nộp giữ nguyên hash. Version phải bất biến để rollback về đúng hành vi; thay đổi cần bundle mới, không sửa ngược version cũ.

## 4. CP3 — Eval gate

- [Limit 10](../../submission/reports/eval-v1-limit10-offline.json) so với baseline đủ mẫu: INCONCLUSIVE, exit 2, vì n=10<15 ([log](../../submission/evidence/gate-inconclusive-offline.txt)).
- [Scratch temperature](../../scratch/v1-temp.yaml) đổi 0.2→1.0: score 0.633333, JSON 1, tool error 0, p95/cost ratio 1. Gate FAIL, exit 1: score_drop=0.133334>0.02 ([report](../../submission/reports/eval-temperature-offline.json), [log](../../submission/evidence/gate-temperature-offline.txt)).

INCONCLUSIVE là thiếu căn cứ, FAIL là đủ căn cứ và có vi phạm; cả hai đều không được coi là PASS. Score drop tương đối bắt giảm chất lượng dù JSON/tool vẫn đạt ngưỡng tuyệt đối. Gate kiểm bằng chứng ở cả baseline/candidate rồi tính đủ năm check, không dừng tại lỗi chất lượng đầu tiên.

## 5. CP4 — Candidate và phát hành

V1 chỉ nêu P1/P2/P3 mà chưa định nghĩa. Codex đề xuất và triển khai hướng bổ sung priority + escalate theo yêu cầu tiếp tục hoàn thiện; giữ logix-mini, temperature 0.2, max_tokens 256, lookup_order(order_id), output JSON. P1 cho sự cố cần xử lý ngay với VIP/nguy cơ truyền thông/hàng giá trị cao bị hỏng; P2 cho sự cố vận hành chưa thuộc P1; P3 cho câu hỏi chung. Escalate theo tín hiệu VIP/nguy cơ truyền thông/hàng hỏng giá trị cao. Đây là đề xuất lab từ ticket/gold đã quan sát, không phải policy doanh nghiệp đã xác nhận.

V2 đã đăng ký có digest `sha256:46305ba1105c65db`. Score tăng 16.6666 điểm %, priority +35 điểm %, escalate +15 điểm %. P95 +49.2 ms, khoảng 4.65%; cost/item +0.000019 USD, 29.69%. Ratio 1.0465≤1.3 và 1.296875≤2.0; không hạ policy để đạt PASS.

- [PR #1](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/pull/1) đã merge sau khi người dùng cho phép, merge SHA `a970c70ac127b47809d0973d06816c0d083e08c7`.
- [Actions xanh thật](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/actions/runs/48955544203): workflow gốc, event **workflow_dispatch**, commit `b7afa32d96199cd19cbd1b88778575a9be825661`; pytest/gate PASS. Sự kiện PR không tự sinh check trong lần thử; tab Checks chưa có run. Không coi manual dispatch là pull_request check tự động hoặc branch protection đã bật.
- [Ảnh Actions](../../submission/evidence/actions-v2-green.png), [ảnh PR sau merge](../../submission/evidence/pr-v2-merged.png), [metadata/log gốc](../../submission/evidence/actions-v2-green.json).
- PAUSED `rel-e476c5afc5`: timeout 0.3 làm coverage 14/20=0.7<0.9 ở cả baseline/candidate, production giữ v1 ([log](../../submission/evidence/cp4-paused-offline.txt)).
- PROMOTED `rel-481ee12385`: coverage 1, gate PASS, production sang v2 ([log](../../submission/evidence/cp4-promoted-offline.txt)). Hai lượt đều offline; còn thiếu trace so v1/v2 trên cùng ticket.

**Lỗi encoding khi thao tác:** Codex đã ghi luật mới qua pipe PowerShell khiến dấu tiếng Việt trong v2 biến thành `?`. Mock vẫn nhận được rule marker và cho metric trên; điều này không chứng minh prompt phù hợp LLM thật. Đây là lỗi thao tác, không phải lựa chọn của học viên. Vì v2 đã đăng ký, không sửa file/registry để xóa dấu vết. Bundle mới `v2-utf8.yaml` được tạo từ v1 bằng script UTF-8 đúng câu chữ dự định, digest `sha256:8e381a270299917b`. Gate so với production v2 PASS, mọi metric bằng v2, p95/cost ratio 1.0. Bản sửa chưa đăng ký/promote trong audit này; cần phát hành như version mới khi tiếp tục với Langfuse. Production vẫn là registry version 2.

Bundle UTF-8 mới đã được push tại [PR #3](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/pull/3); PR đang mở, chưa merge/promote. Không thay bundle đã đăng ký để làm lại lịch sử.

## 6. CP5 — Báo cáo sự cố mô phỏng

Mã `INC-D26-2A202603606-01` là ticket **diễn tập lab**, không phải sự cố sản xuất thật.

| UTC ngày 12/12/2026 | Sự kiện | Release ID | Production sau xử lý |
|---|---|---|---|
| 09:06:21 | PAUSED | rel-e476c5afc5 | v1 |
| 09:06:21 | PROMOTED | rel-481ee12385 | v2 |
| 09:07:40 | BLOCKED | rel-4eb7b67266 | v2 |
| 09:08:21 | OVERRIDE-PROMOTED | rel-1c74f65411 | v3 |
| 09:08:22 | ROLLED-BACK | rel-a9341824d9 | v2 |

Giờ Việt Nam=UTC+7. [Audit append-only gốc](../../release/audit_log.jsonl), không sửa tay để dựng timeline.

CLI make-fault sinh v3 từ production v2, digest `sha256:36f74eee7db50f9e`. [Diff](../../submission/evidence/hotfix-diff-offline.txt): chỉ max_tokens **256→40**; đã tính lại make_fault(v2,MSSV) để xác minh không sửa hotfix sau khi sinh.

Nguyên nhân: output budget quá thấp cắt JSON trước khi hoàn tất. 20/20 item finish_reason=length; JSON valid 0%, score 0. Ví dụ T001 cắt ở summary `bình hoa t`; T002 cắt ở `ghi sai số nh` trong [report sau override](../../submission/reports/eval-v3-after-override-offline.json). Cả hai trace ID null, còn thiếu hai trace Langfuse bắt buộc.

Gate hỏng JSON valid **0<0.95** và score drop **0.933333>0.02**. Tool error 0, latency ratio≈0.886117, cost ratio≈0.843373 vẫn đạt. Vì JSON đã vi phạm ngưỡng tuyệt đối, **policy chỉ giữ các ngưỡng tuyệt đối hiện có cũng bắt được hotfix này**; check tương đối bổ sung căn cứ về mức sụt chất lượng.

- [PR #2](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/pull/2) mở vào main, **không merge**.
- [Actions đỏ thật](https://github.com/An041003/K5-Track2-DAY26-NguyenBinhAn-2A202603606-LLMOps-AgentOps-Release-Observability/actions/runs/48956011800), event workflow_dispatch, commit `b00774d3e91c54375581e963f93b208ebc13a851`: pytest PASS, eval gate FAIL. [Ảnh đỏ](../../submission/evidence/actions-v3-red.png), [ảnh PR](../../submission/evidence/pr-v3-main.png), [metadata](../../submission/evidence/actions-v3-red.json).
- Override reason thật: `LAB SIMULATION: controlled forced promotion to observe regression, followed by immediate rollback`, ticket `INC-D26-2A202603606-01` ([log](../../submission/evidence/cp5-override-offline.txt)).
- Rollback dùng `--to-version 2`, reason `LAB SIMULATION: truncated JSON at max_tokens=40; restore verified v2 max_tokens=256`, cùng ticket, `--no-trace`. Thời gian subprocess và ghi log đo được **0.277861 giây**, gồm khởi động Python; không phải benchmark triển khai mạng ([log](../../submission/evidence/rollback-duration-offline.txt)).
- Rollback chỉ dời label tới bundle đã có, không build/deploy lại code; cần registry, bundle cũ đúng digest, quyền dời label, reason/ticket.
- Đề xuất kiểm soát override: phê duyệt độc lập, reason/ticket bắt buộc, giới hạn thời gian/phạm vi, giám sát sau override và tiêu chí rollback. Chưa có kiểm soát tổ chức thật được triển khai.
- Phòng ngừa: review max_tokens, kiểm JSON/finish_reason trước promotion, giữ gate/cảnh báo regression; không coi latency/cost giảm do output bị cắt là cải tiến.

## 7. Bonus

**B1:** ba test riêng kiểm stable giữ nguyên khi ramp 5%→25%→50%; abort trả drain sắp xếp, giữ canary đang mở nhưng đưa session mới về stable; biên bucket bằng percent và tái gán sau end_session. Mutation cô lập bằng router tính lại cohort mỗi lượt làm hai test fail (2 failed, 1 passed); source thật giữ bản đúng. Hash ổn định chưa đủ vì ngưỡng phần trăm thay đổi có thể đổi cohort; phải lưu assignment cho cả session. Test có hỗ trợ AI, học viên cần giải thích được.

**B2:** PSI **0.6219→drift** ([log](../../submission/evidence/drift-offline.txt)). Drift so 20 ticket main theo MSSV với toàn bộ peak; eval peak dùng 20 ticket peak theo MSSV, không đồng nhất hai phạm vi.

| Metric cùng v2 | main | peak |
|---|---:|---:|
| score | 0.933333 | 0.833333 |
| category | 1.00 | 0.75 |
| priority | 0.90 | 0.85 |
| escalate | 0.90 | 0.90 |
| JSON valid | 1.00 | 0.95 |
| p95 mô phỏng | 1106.4 ms | 1115.0 ms |
| cost/item mô phỏng | 0.000083 USD | 0.000083 USD |

[Report peak](../../submission/reports/eval-v2-peak-offline.json) là offline. Cùng bundle vẫn đổi metric khi phân phối/mẫu khác. PSI đo đầu vào lệch, không tự chứng minh model lỗi. Đề xuất theo dõi từ 0.1, điều tra khi >0.2, đủ mẫu và lệch nhiều cửa sổ, kết hợp chất lượng để giảm báo động giả; chưa phải cấu hình đã triển khai/lựa chọn cuối của học viên.

## 8. Kiểm chứng và công việc còn lại

- **14 report eval** tính lại bằng evaluator gốc: metrics và từng output/correctness/cost/latency khớp; 3 digest registry khớp file; 5 dòng audit khớp gate/evidence và production cuối v2 ([log](../../submission/evidence/artifact-verification.txt)).
- **29/29 file bị cấm sửa giữ nguyên hash**; release.py chỉ thay hàm được phép. Không sửa data/policy/v1/CLI/test giảng viên.
- Không commit .env/key/reference pack/ghi chú nội bộ. Ảnh GitHub chụp trang thật, không dựng DOM hoặc màu check.
- Artifact CLI, hồ sơ hotfix và evidence hiện có đã được push lên main; v3 lưu làm hồ sơ tái lập theo SUBMISSION, PR #2 vẫn không merge và production giữ v2.
- Còn lại: tạo Langfuse project/key; chạy CP1 và các lượt eval/release có trace bằng CLI, thu ảnh/trace ID thật; khắc phục check PR tự động thay cho chỉ workflow_dispatch; phát hành candidate UTF-8 theo version mới; học viên tự đánh giá và tự nộp LMS.
- Giữ nguyên report/audit offline. Khi chạy có trace, tạo release/report mới; không sửa traced=false thành true hoặc tự điền trace ID vào JSON cũ.

## 9. Tự đánh giá

Chưa đủ căn cứ tự nhận hoàn thành C1–C6 hoặc 100/100. Code/chức năng có kết quả, nhưng CP1, evidence Langfuse và check PR tự động còn thiếu; bản sửa encoding cần phát hành tiếp. Không biết test ẩn/điểm chính thức.

Nhận xét kỹ thuật: gate cần ưu tiên thiếu bằng chứng; version bất biến áp dụng cả khi sửa lỗi thao tác; output bị cắt có thể làm latency/cost trông tốt hơn trong khi chất lượng bằng 0. Trải nghiệm cá nhân, tự chấm theo rubric và khó khăn học viên thấy quan trọng nhất cần chính học viên đọc/xác nhận trước khi nộp.

## 10. Tham khảo và AI

- RULES.md, CHECKPOINTS.md, RUBRIC.md, SUBMISSION.md và docstring source giảng viên.
- Day26_NguyenBinhAn_Reference_Pack do học viên cung cấp: chỉ tích hợp đúng hàm TODO, không xuất bản pack.
- [Langfuse ADK cookbook](https://langfuse.com/integrations/frameworks/google-adk), [Gemini API keys](https://aistudio.google.com/docs/api-key).
- ChatGPT/Codex hỗ trợ đọc đề, code, đề xuất priority/escalate, test, CLI/CI, ảnh GitHub thật và báo cáo. Chưa có generation Gemini/trace Langfuse được quan sát; không dùng placeholder làm evidence.
