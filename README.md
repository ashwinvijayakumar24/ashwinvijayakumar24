# Ashwin Vijayakumar

I study CS at Georgia Tech and build the systems underneath AI models: the servers that run them, the loops that train them, and the sandboxes their agents work in. SWE intern at **AWS** (Fall 2026) and **Databricks** (Summer 2027).

This is the kind of problem I like. Same twelve requests, same GPU, different scheduler:

<a href="https://github.com/ashwinvijayakumar24/llm_serving_layer">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/batching_dark.svg">
  <img alt="Animation of twelve requests on a GPU with four slots. Static batching waits for the slowest request in each group and takes 21 steps. Continuous batching refills a slot as soon as it frees up and takes 13." src="assets/batching_light.svg">
</picture>
</a>

## Guess first, then click

Six projects, one question each.

<details>
<summary><b>1.</b> My LLM server was slow, so I profiled an H200 while it generated text. How much of each step was the GPU idle? <i>7%, 25% or 57%?</i></summary>

**57%.** It was waiting for Python. Recording the step once as a CUDA graph and replaying it made decoding 2.07× faster with identical output. On a slower L40S the GPU was idle only 7% of the time, and the same fix barely helped.

→ [**llm_serving_layer**](https://github.com/ashwinvijayakumar24/llm_serving_layer): paged KV cache, continuous batching, tensor parallelism and routing for Llama, measured against vLLM and SGLang (both still faster, and the write-up explains why).
</details>

<details>
<summary><b>2.</b> On Kubernetes, a third of the agent runs on one node froze for 11 to 13 seconds. <i>Slow disk, full CPU, or a ghost?</i></summary>

**A ghost.** New pods were reusing the network addresses of deleted ones, and Linux kept sending packets to the dead owner. It took a packet capture to see it.

→ [**agent_sandbox_infra**](https://github.com/ashwinvijayakumar24/agent_sandbox_infra): a Go control plane that runs AI agents in isolated sandboxes. In one run I killed workers, sandboxes and the scheduler, and all 6,000 tasks still ended with exactly one result.
</details>

<details>
<summary><b>3.</b> Training goes faster if the model may learn from answers an older version of itself wrote. How many updates old is too old? <i>1, 4 or 8?</i></summary>

**8, if you do nothing about it.** Up to 4 updates old, accuracy held. At 8, the uncorrected run collapsed to 0.2%, while runs that gave stale answers less weight stayed at 48% and 49%. That is one run each, so read it as a warning sign and not a law.

→ [**rl-post-training-systems**](https://github.com/ashwinvijayakumar24/rl-post-training-systems): reinforcement learning for small Llama models, where generating and training overlap. Steps are 1.59× faster on two H200s.
</details>

<details>
<summary><b>4.</b> I added an AI reranker to our search. The new results matched the old ones to 17 significant figures. <i>Perfect, or broken?</i></summary>

**Broken.** The model had a 100-token limit and spent all 100 thinking, so it returned an empty answer. The code ignored the empty answer and kept the old order, so nothing crashed. The only clue was that the numbers agreed too well.

→ [**noesis**](https://github.com/ashwinvijayakumar24/noesis): my paused startup, now open source. It critiques a research manuscript before submission with an 18-step LangGraph pipeline.
</details>

<details>
<summary><b>5.</b> My stock exchange's benchmark said a fill costs the same however many price levels an order sweeps through. What was wrong? <i>The engine, the benchmark, or both?</i></summary>

**Both.** The engine stopped matching after the first price level. The benchmark put so many orders at the best price that the sweep never reached a second one, so it never noticed. I fixed the two together, withdrew the old table and added tests.

→ [**limit_order_book**](https://github.com/ashwinvijayakumar24/limit_order_book): a C++20 matching engine with three threads that talk only through lock-free queues.
</details>

<details>
<summary><b>6.</b> I wrote the same CUDA attention kernel three times. At 2,048 tokens the second took 1,412 µs and the third took 191. <i>Better math, or more of the GPU?</i></summary>

**More of the GPU.** The second version launched only 32 blocks of work, so most of the chip sat idle. The third splits the cache into chunks, runs them in parallel and merges the results exactly. PyTorch's own kernel takes 189 µs, so mine is close but still behind.

→ [**llm_inference_engine**](https://github.com/ashwinvijayakumar24/llm_inference_engine): Llama 3.2 1B from scratch, with the forward pass, KV cache, quantization and kernel written by hand. It runs underneath the serving layer in question 1.
</details>

## Smaller things

Some of my other repos are about football. I [fine-tuned a small Llama on NFL play-by-play](https://github.com/ashwinvijayakumar24/lora_finetuning_nfl) and wrote a [draft assistant](https://github.com/ashwinvijayakumar24/fantasy-football-bot) for my fantasy league. I also [profiled where reinforcement learning time goes](https://github.com/ashwinvijayakumar24/grpo-rollout-profiling), and expected the wrong half of the loop to be slow.

[LinkedIn](https://www.linkedin.com/in/24ashwinv)
