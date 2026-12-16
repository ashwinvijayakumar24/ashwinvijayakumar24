# Welcome to Ashwin's GitHub

Hey stranger, I'm Ashwin and I study CS at Georgia Tech. I'm an incoming software engineer intern at **Databricks** and before that I interned at **AWS**. I also previously founded **Noesis**, an AI reviewer for research papers.

I'm interested in anything related to LLM inference, ML and low-latency infrastructure, distributed systems, applied AI products and agents, quantitative finance, startups, and building the next generation of software!

Other than my computer skills I enjoy playing soccer (hence the profile photo, SIUUU), basketball, flag football, and volleyball. I also love watching movies, playing poker, hiking, and engaging in philosophical discourse.

## Check out some of my projects below

**[Distributed LLM Serving Layer](https://github.com/ashwinvijayakumar24/llm_serving_layer)** · Python, PyTorch, CUDA<br>
A multi-GPU server for Llama models with continuous batching, a paged KV cache and prefix-aware routing. Benchmarked against vLLM and SGLang, with a write-up of where they're still faster and why.

**[LLM Inference Engine](https://github.com/ashwinvijayakumar24/llm_inference_engine)** · Python, CUDA C++<br>
The engine under that server: Llama 3.2 1B written from scratch, including a CUDA attention kernel within 3% of PyTorch's at 512+ cached tokens.

**[Asynchronous RL Post-Training System](https://github.com/ashwinvijayakumar24/rl-post-training-systems)** · PyTorch, vLLM, NCCL<br>
Reinforcement learning for small Llama models. Generating and training overlap instead of taking turns, which makes each step 1.59× faster on two H200s.

**[AI Agent Sandbox Infrastructure](https://github.com/ashwinvijayakumar24/agent_sandbox_infra)** · Go, Kubernetes, PostgreSQL<br>
Runs thousands of AI agents in isolated sandboxes. In a 6,000-task test, every task finished with exactly one result while I killed workers, sandboxes and the scheduler.

**[Low-Latency Matching Engine](https://github.com/ashwinvijayakumar24/limit_order_book)** · C++20<br>
A stock exchange matching engine: three threads connected by lock-free queues, with a binary TCP protocol.

**[Noesis](https://github.com/ashwinvijayakumar24/noesis)** · Python, LangGraph, FastAPI<br>
My startup, now paused and open source. An 18-step pipeline that critiques a research paper before submission, plus the evaluation that showed what worked and what didn't.

[LinkedIn](https://www.linkedin.com/in/24ashwinv)
