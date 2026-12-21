require "net/http"

# Creates AWBs with Sameday and the invoice with Oblio after an order is paid.
class Shipping
  SAMEDAY_API = "https://api.sameday.ro/api/awb".freeze
  OBLIO_API = "https://www.oblio.eu/api/docs/invoice".freeze

  def self.summarize(order)
    OpenAI::Client.new.chat(parameters: { model: "gpt-4.1-mini", messages: [{ role: "user", content: order.notes }] })
  end
end
