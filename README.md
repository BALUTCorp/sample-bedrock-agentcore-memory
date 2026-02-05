# AWS Bedrock AgentCore Memory Demo

Demo sử dụng AgentCore Memory cho AI Agent chăm sóc khách hàng Vinamilk.

## Tính năng

- **Short-term Memory**: Lưu trữ lịch sử hội thoại trong session
- **Long-term Memory**: Trích xuất và lưu trữ thông tin dài hạn
  - Session summaries
  - User preferences  
  - Semantic facts

## Cài đặt

```bash
pip install bedrock-agentcore
```

## Cấu hình AWS Credentials

```bash
aws configure
```

Hoặc set environment variables:
```bash
export AWS_ACCESS_KEY_ID=your_access_key
export AWS_SECRET_ACCESS_KEY=your_secret_key
export AWS_DEFAULT_REGION=us-west-2
```

## Chạy demo

```bash
python sample-code.py
```

## Tài liệu tham khảo

- [AgentCore Memory Documentation](https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-customer-scenario.html)
- [AgentCore SDK Quickstart](https://aws.github.io/bedrock-agentcore-starter-toolkit/user-guide/memory/quickstart.html)

## Disclaimer

For educational/reference purposes only. Not production-ready, use at your own risk.
