# jwt-tool

**解码 JWT：header、payload、exp 剩余时间。零依赖。**

调试认证问题时把 token 粘进来即可，不做签名验证（验证需要密钥，那是服务端的事）。

## 用法

```bash
python3 jwt_tool.py "eyJhbGciOi..."
```

## License

MIT
