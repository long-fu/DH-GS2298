num_hidden_layers = 64
num_key_value_heads = 8
hidden_size = 5120
num_attention_heads = 40
maxPrefillBatchSize = 1
maxSeqLen = 18192
worldSize = 4
out = 4*num_hidden_layers*num_key_value_heads*(hidden_size/num_attention_heads)*(maxPrefillBatchSize*maxSeqLen)/worldSize/(1024 * 1024 * 1024)
print(out)