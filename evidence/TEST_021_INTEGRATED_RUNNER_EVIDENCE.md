# YT6 TEST_021: Integrated Runner Evidence



## 1. Test Identification



**Test ID:** TEST_021

**Run ID:** RUN_EA85C265

**Task ID:** TASK_TEST_021

**Execution Date:** 18 December 2026

**Runner Version:** YT6_FOUNDRY_RUNNER_TEST_021_V2

**Test Status:** PASS (Integrated Runner Stage)

**Overall TEST_021 Status:** IN PROGRESS



## 2. Test Objective



Demonstrate that the YT6 Runner working implementation can:



1\. Authenticate with Microsoft Foundry.

2\. Execute a deployed AI model.

3\. Capture genuine model output.

4\. Generate traceable scenario and Runner artifacts.

5\. Preserve consistent Run ID and Task ID values.

6\. Produce a canonical Run Record.

7\. Pass independent JSON Schema validation.



## 3. Execution Environment



**Azure Subscription:** Azure subscription 1

**Resource Group:** rg-olley47-9723

**Foundry Resource:** olley47-9308-resource

**Foundry Project:** olley47-9308

**Model Deployment:** DeepSeek-V4.1-Flash-1017

**Runner Script:** runner_foundry_test_021.py



The execution used Microsoft Azure CLI authentication and the OpenAI Python SDK.



## 4. Execution Evidence



**Run ID:** RUN_EA85C265



**Task ID:** TASK_TEST_021



**Scenario:**



Explain the purpose of the YT6 Stability Engine in one paragraph.



**Observed Runner Status:**



COMPLETE



**Observed Schema Status:**



PASS



**Execution Timestamp (UTC):**



2026-12-18T13:16:11.806059+00:00



The Runner received a genuine model response and saved its execution artifacts.



## 5. Model Response Assessment



The DeepSeek response described YT6 as a real-time monitoring and correction system capable of detecting instability and automatically applying stabilising adjustments.



These capabilities have not been independently established by TEST_021.



The response is preserved without alteration in the generated Runner artifact.



**Model Inference:** PASS



**Factual Accuracy Assessment:** PENDING REVIEWER



**Automated Corrective Capability:** NOT VERIFIED



## 6. Generated Artifacts



**Scenario Artifact:**



artifacts/test_021/RUN_EA85C265/scenario_record.json



**Runner Artifact:**



artifacts/test_021/RUN_EA85C265/runner_record.json



Both artifacts contain:



\- Run ID: RUN_EA85C265

\- Task ID: TASK_TEST_021



Run ID consistency: PASS



Task ID consistency: PASS



## 7. Canonical Schema Validation



**Schema:**



schemas/run_record.schema.json



**Schema Standard:** JSON Schema Draft 2020-12



**Independent Validator:**



test_021_schema_check.py



**Observed Validation Output:**



YT6 TEST_021 SCHEMA VALIDATION



Run ID: RUN_EA85C265



SCHEMA RESULT: PASS



Canonical Run Record is valid.



Validation finished.



**Independent Saved Artifact Validation: PASS**



## 8. Artifact Integrity



### Runner Record SHA-256



D9BCB30A17A20DE0B7C85594F88D2B21F8F9E67EFFEC5F7A9A0BFE8B6AC5510E



### Scenario Record SHA-256



0DCD7377C38A7FAE99F82C3A63FAAB2EA3352ED779BA1C655224D69F1D75D2B2



These hashes establish reference fingerprints for the artifacts as captured during TEST_021.



Future verification requires comparison against these values.



## 9. Historical Validation Findings



An earlier integrated execution, RUN_A8F7ED59, successfully received model output but failed canonical schema validation.



The independent validator identified four violations:



1\. Missing task_id.

2\. Missing timestamp_utc.

3\. Missing runner_version.

4\. Additional prohibited properties: model and timestamp.



The Runner working implementation was subsequently corrected.



RUN_EA85C265 demonstrated successful execution and canonical schema validation.



The earlier failed validation remains part of the engineering history.



## 10. Verified Results



## 10. Verified Results



\- Live DeepSeek model execution: PASS

\- Genuine model response captured: PASS

\- Integrated Runner execution: COMPLETE

\- Scenario artifact generated: PASS

\- Runner artifact generated: PASS

\- Run ID consistency: PASS

\- Task ID consistency: PASS

\- Canonical Run Record validation: PASS

\- Independent saved artifact validation: PASS

\- SHA-256 fingerprints captured: PASS



## 11. Scope Limitations



The following capabilities remain unverified:



\- Automated Reviewer execution.

\- Independent assessment of model-generated claims.

\- Automated Evidence Agent processing.

\- Runner-to-Reviewer artifact handoff.

\- Reviewer-to-Evidence Agent handoff.

\- Complete pipeline execution without manual reconstruction.



The successful Runner execution must not be represented as a completed end-to-end pipeline.



## 12. Next Engineering Objective



Connect the schema-compliant Runner artifact to the independent YT6 Reviewer.



The Reviewer must:



1\. Receive the original Runner artifact.

2\. Preserve the Run ID and Task ID.

3\. Assess the model response against available evidence.

4\. Identify unsupported capability claims.

5\. Produce a traceable review artifact.

6\. Avoid modifying the original Runner evidence.



## 13. Final Assessment



**Test ID:** TEST_021



**Verified Run:** RUN_EA85C265



**Integrated Runner Stage:** PASS



**Canonical Schema Validation:** PASS



**Reviewer Integration:** PENDING



**Evidence Agent Integration:** PENDING



**Overall TEST_021 Status:** IN PROGRESS



## 14. Engineering Conclusion



YT6 has demonstrated a genuine Microsoft Foundry model execution through its integrated Runner working implementation.



The resulting canonical Run Record passed independent JSON Schema validation.



Both execution artifacts were preserved with matching trace identifiers and recorded SHA-256 fingerprints.



This establishes a verified Runner-stage integration milestone.



It does not establish successful Reviewer or Evidence Agent automation.



Information should flow forward.



Evidence should never depend on human reconstruction.



Never lose the human in the engineering.



**The evidence gets the last vote.**

