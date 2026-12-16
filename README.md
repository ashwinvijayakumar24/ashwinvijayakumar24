# Hey, I'm Ashwin

I study CS at Georgia Tech. I'm an incoming software engineer intern at **Databricks** (AI infrastructure, Summer 2027), and before that I interned at **AWS** (Fall 2026) and founded **Noesis**, an AI reviewer for research papers.

I'm into ML systems, distributed systems, low-latency code and startups.

## Projects

**[llm_serving_layer](https://github.com/ashwinvijayakumar24/llm_serving_layer)** · Python, PyTorch, CUDA<br>
A multi-GPU server for Llama models with continuous batching, a paged KV cache and prefix-aware routing. Benchmarked against vLLM and SGLang, with a write-up of where they're still faster and why.

**[llm_inference_engine](https://github.com/ashwinvijayakumar24/llm_inference_engine)** · Python, CUDA C++<br>
The engine under that server: Llama 3.2 1B written from scratch, including a CUDA attention kernel within 3% of PyTorch's at 512+ cached tokens.

**[rl-post-training-systems](https://github.com/ashwinvijayakumar24/rl-post-training-systems)** · PyTorch, vLLM, NCCL<br>
Reinforcement learning for small Llama models. Generating and training overlap instead of taking turns, which makes each step 1.59× faster on two H200s.

**[agent_sandbox_infra](https://github.com/ashwinvijayakumar24/agent_sandbox_infra)** · Go, Kubernetes, PostgreSQL<br>
Runs thousands of AI agents in isolated sandboxes. In a 6,000-task test, every task finished with exactly one result while I killed workers, sandboxes and the scheduler.

**[limit_order_book](https://github.com/ashwinvijayakumar24/limit_order_book)** · C++20<br>
A stock exchange matching engine: three threads connected by lock-free queues, with a binary TCP protocol.

**[noesis](https://github.com/ashwinvijayakumar24/noesis)** · Python, LangGraph, FastAPI<br>
My startup, now paused and open source. An 18-step pipeline that critiques a research paper before submission, plus the evaluation that showed what worked and what didn't.

[LinkedIn](https://www.linkedin.com/in/24ashwinv)
