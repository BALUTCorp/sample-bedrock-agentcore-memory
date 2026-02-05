"""
AWS Bedrock AgentCore Memory - Sample Code
Dựa trên: https://docs.aws.amazon.com/bedrock-agentcore/latest/devguide/memory-customer-scenario.html

Scenario: AI Agent Chăm Sóc Khách Hàng Vinamilk
Sử dụng AgentCore Memory để cung cấp hỗ trợ cá nhân hóa,
duy trì lịch sử hội thoại và trích xuất insights về sở thích
sản phẩm sữa của khách hàng.

DISCLAIMER
For educational/reference purposes only
Not production-ready, use at your own risk
No warranty provided - test thoroughly before use
Author not liable for any damages or issues
"""

import time
from datetime import datetime

# Cài đặt: pip install bedrock-agentcore
from bedrock_agentcore.memory import MemoryClient

# ============================================================
# CONFIGURATION
# ============================================================
REGION = "us-west-2"  # Thay đổi region nếu cần

# ============================================================
# Step 1: Tạo AgentCore Memory với strategies
# ============================================================
def create_memory_with_strategies():
    """
    Tạo memory resource với cả short-term và long-term memory capabilities.
    Cấu hình strategies để xác định thông tin nào cần trích xuất.
    """
    print("=" * 60)
    print("Step 1: Tạo AgentCore Memory")
    print("=" * 60)
    
    client = MemoryClient(region_name=REGION)
    
    # Tạo memory với các strategies cho long-term memory
    memory = client.create_memory_and_wait(
        name=f"VinamilkCustomerCare_{datetime.now().strftime('%Y%m%d%H%M%S')}",
        description="Memory for Vinamilk customer care conversations",
        strategies=[
            {
                # Strategy để tạo summary của mỗi session
                "summaryMemoryStrategy": {
                    "name": "SessionSummarizer",
                    "namespaces": ["/summaries/{actorId}/{sessionId}/"]
                }
            },
            {
                # Strategy để học sở thích người dùng
                "userPreferenceMemoryStrategy": {
                    "name": "PreferenceLearner",
                    "namespaces": ["/users/{actorId}/preferences/"]
                }
            },
            {
                # Strategy để trích xuất semantic facts
                "semanticMemoryStrategy": {
                    "name": "FactExtractor",
                    "namespaces": ["/facts/{actorId}/"]
                }
            }
        ]
    )
    
    print(f"✅ Memory created successfully!")
    print(f"   Memory ID: {memory.get('id')}")
    print(f"   Name: {memory.get('name')}")
    print()
    
    return client, memory


# ============================================================
# Step 2 & 3: Bắt đầu session và capture conversation history
# ============================================================
def capture_conversation(client, memory_id, actor_id, session_id):
    """
    Tạo session mới và capture các turns của conversation.
    Điều này populate short-term memory và cung cấp data cho long-term memory strategies.
    """
    print("=" * 60)
    print("Step 2 & 3: Capture Conversation History")
    print("=" * 60)
    
    # Tạo conversation events - mô phỏng cuộc hội thoại chăm sóc khách hàng Vinamilk
    messages = [
        ("Xin chào! Em là trợ lý ảo Vinamilk. Em có thể hỗ trợ gì cho anh/chị ạ?", "ASSISTANT"),
        ("Chào em, chị là Lan. Chị muốn hỏi về sữa tươi Vinamilk 100% cho bé 3 tuổi nhà chị.", "USER"),
        ("Dạ chào chị Lan! Em rất vui được hỗ trợ chị. Với bé 3 tuổi, chị có thể chọn Sữa tươi Vinamilk 100% Organic hoặc Sữa tươi Vinamilk có đường/không đường ạ. Bé nhà chị có dị ứng lactose không ạ?", "ASSISTANT"),
        ("Bé nhà chị không bị dị ứng. Chị thích loại organic vì muốn cho bé uống sản phẩm tự nhiên.", "USER"),
        ("lookup_product(product_name='Vinamilk Organic')", "TOOL"),
        ("Dạ tuyệt vời ạ! Sữa tươi Vinamilk 100% Organic rất phù hợp cho bé. Sản phẩm được làm từ sữa bò organic, không chất bảo quản, giàu canxi và vitamin D giúp bé phát triển chiều cao. Chị muốn em tư vấn thêm về chương trình khuyến mãi không ạ?", "ASSISTANT"),
        ("Có chương trình gì không em? À mà chị hay mua ở siêu thị Coopmart gần nhà.", "USER"),
        ("check_promotion(product='Organic', store='Coopmart')", "TOOL"),
        ("Dạ hiện tại Vinamilk đang có chương trình mua 2 lốc Organic tặng 1 hộp sữa chua Vinamilk tại hệ thống Coopmart ạ. Chương trình áp dụng đến hết tháng này. Chị muốn em gửi thông tin khuyến mãi qua Zalo hay email ạ?", "ASSISTANT"),
        ("Gửi qua Zalo cho chị nhé, số 0901234567. À chị cũng muốn đăng ký thành viên Vinamilk luôn.", "USER"),
        ("register_member(name='Lan', phone='0901234567', channel='Zalo')", "TOOL"),
        ("Dạ em đã ghi nhận số Zalo của chị và đăng ký thành viên Vinamilk cho chị rồi ạ. Chị sẽ được tích điểm mỗi lần mua hàng và nhận ưu đãi độc quyền. Em sẽ gửi thông tin khuyến mãi qua Zalo cho chị. Chị còn cần hỗ trợ gì thêm không ạ?", "ASSISTANT"),
        ("Cảm ơn em nhiều! Chị sẽ ra Coopmart mua thử. Hẹn gặp lại em.", "USER"),
        ("Dạ cảm ơn chị Lan đã tin tưởng Vinamilk ạ! Chúc bé nhà chị hay ăn chóng lớn. Nếu cần hỗ trợ, chị cứ liên hệ em nhé. Chúc chị một ngày tốt lành!", "ASSISTANT"),
    ]
    
    # Ghi tất cả messages vào memory
    client.create_event(
        memory_id=memory_id,
        actor_id=actor_id,
        session_id=session_id,
        messages=messages
    )
    
    print(f"✅ Conversation captured!")
    print(f"   Actor ID: {actor_id}")
    print(f"   Session ID: {session_id}")
    print(f"   Messages: {len(messages)} turns")
    print()
    
    return messages


# ============================================================
# Step 4: Chờ long-term memory extraction
# ============================================================
def wait_for_extraction(wait_seconds=60):
    """
    Chờ quá trình extraction chạy trong background.
    Process này phân tích events và trích xuất long-term memories.
    """
    print("=" * 60)
    print("Step 4: Waiting for Long-term Memory Extraction")
    print("=" * 60)
    print(f"⏳ Waiting {wait_seconds} seconds for extraction process...")
    
    for i in range(wait_seconds, 0, -10):
        print(f"   {i} seconds remaining...")
        time.sleep(10)
    
    print("✅ Extraction should be complete!")
    print()


# ============================================================
# Step 5: Retrieve từ Short-term Memory
# ============================================================
def retrieve_short_term_memory(client, memory_id, actor_id, session_id):
    """
    Load conversation history hiện tại từ short-term memory.
    Giúp agent hiểu context của cuộc hội thoại đang diễn ra.
    """
    print("=" * 60)
    print("Step 5: Retrieve Short-term Memory")
    print("=" * 60)
    
    # Lấy K turns gần nhất
    turns = client.get_last_k_turns(
        memory_id=memory_id,
        actor_id=actor_id,
        session_id=session_id,
        k=5  # Lấy 5 turns gần nhất
    )
    
    print("📝 Recent conversation turns:")
    if turns:
        for turn in turns:
            for msg in turn:
                role = msg.get('role', 'UNKNOWN')
                content = msg.get('content', {}).get('text', '')
                print(f"   [{role}]: {content[:80]}...")
    else:
        print("   No turns found")
    print()
    
    return turns


# ============================================================
# Step 6: Retrieve từ Long-term Memory (Semantic Search)
# ============================================================
def retrieve_long_term_memory(client, memory_id, actor_id):
    """
    Thực hiện semantic search trên long-term memories để tìm insights
    về preferences, order history, hoặc concerns của user.
    """
    print("=" * 60)
    print("Step 6: Retrieve Long-term Memory")
    print("=" * 60)
    
    # Query summaries
    print("🔍 Tìm kiếm tóm tắt cuộc hội thoại...")
    summaries = client.retrieve_memories(
        memory_id=memory_id,
        namespace=f"/summaries/{actor_id}/",
        query="tóm tắt nội dung tư vấn khách hàng"
    )
    
    if summaries:
        print("📋 Tóm tắt cuộc hội thoại:")
        for mem in summaries:
            print(f"   - {mem}")
    else:
        print("   Chưa có tóm tắt")
    print()
    
    # Query user preferences
    print("🔍 Tìm kiếm sở thích khách hàng...")
    preferences = client.retrieve_memories(
        memory_id=memory_id,
        namespace=f"/users/{actor_id}/preferences/",
        query="sở thích sản phẩm và kênh liên lạc của khách hàng"
    )
    
    if preferences:
        print("⚙️ Sở thích khách hàng:")
        for pref in preferences:
            print(f"   - {pref}")
    else:
        print("   Chưa có thông tin sở thích")
    print()
    
    # Query semantic facts
    print("🔍 Tìm kiếm thông tin khách hàng...")
    facts = client.retrieve_memories(
        memory_id=memory_id,
        namespace=f"/facts/{actor_id}/",
        query="thông tin về khách hàng và gia đình"
    )
    
    if facts:
        print("📌 Thông tin đã trích xuất:")
        for fact in facts:
            print(f"   - {fact}")
    else:
        print("   Chưa có thông tin")
    print()
    
    return summaries, preferences, facts


# ============================================================
# Cleanup
# ============================================================
def cleanup_memory(client, memory_id):
    """Xóa memory resource sau khi test xong."""
    print("=" * 60)
    print("Cleanup")
    print("=" * 60)
    
    response = input("Do you want to delete the memory resource? (y/n): ")
    if response.lower() == 'y':
        client.delete_memory(memory_id=memory_id)
        print(f"✅ Memory {memory_id} deleted!")
    else:
        print(f"ℹ️ Memory {memory_id} kept for further testing")
    print()


# ============================================================
# MAIN
# ============================================================
def main():
    """
    Demo đầy đủ AgentCore Memory workflow cho Customer Support scenario.
    """
    print("\n" + "=" * 60)
    print("🥛 AWS Bedrock AgentCore Memory Demo")
    print("   Vinamilk Customer Care AI Agent")
    print("=" * 60 + "\n")
    
    # Định nghĩa identifiers
    actor_id = "KhachHang_Lan"
    session_id = f"VinamilkSupport_{datetime.now().strftime('%Y%m%d%H%M%S')}"
    
    try:
        # Step 1: Tạo memory
        client, memory = create_memory_with_strategies()
        memory_id = memory.get("id")
        
        # Step 2 & 3: Capture conversation
        capture_conversation(client, memory_id, actor_id, session_id)
        
        # Step 4: Chờ extraction
        wait_for_extraction(wait_seconds=60)
        
        # Step 5: Retrieve short-term memory
        retrieve_short_term_memory(client, memory_id, actor_id, session_id)
        
        # Step 6: Retrieve long-term memory
        retrieve_long_term_memory(client, memory_id, actor_id)
        
        # Cleanup
        cleanup_memory(client, memory_id)
        
        print("=" * 60)
        print("✅ Demo completed successfully!")
        print("=" * 60)
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        print("\nTroubleshooting:")
        print("1. Đảm bảo đã cài đặt: pip install bedrock-agentcore")
        print("2. Đảm bảo AWS credentials đã được cấu hình")
        print("3. Đảm bảo có quyền truy cập Bedrock AgentCore")
        print(f"4. Kiểm tra region: {REGION}")
        raise


if __name__ == "__main__":
    main()
