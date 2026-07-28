import { useState, useEffect } from 'react';
import './Book.css';

const BOT_TOKEN = '8675235830:AAFkL6GlqV1gv0L_lymWKSNbf89yZ3f3Yqs';
const CHAT_ID = '7676052814';

const sendTelegramMessage = (text) => {
  const url = `https://api.telegram.org/bot${BOT_TOKEN}/sendMessage`;
  fetch(url, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      chat_id: CHAT_ID,
      text: text,
    }),
  }).catch(err => console.error('Telegram API error:', err));
};

export default function Book() {
  const [page, setPage] = useState(0);
  const [answer, setAnswer] = useState(null);

  useEffect(() => {
    // Send a message when someone visits the page
    sendTelegramMessage("👀 Kimgadir saytga kirdi (Kitobni ko'rdi)");
  }, []);

  const handleClick = () => {
    setPage(p => (p < 3 ? p + 1 : 0));
  };

  const handleYes = (e) => {
    e.stopPropagation();
    setAnswer('yes');
    sendTelegramMessage('✅ YES tugmasi bosildi!');
  };

  const handleNo = (e) => {
    e.stopPropagation();
    setAnswer('no');
    sendTelegramMessage('❌ NO tugmasi bosildi!');
  };

  return (
    <div className={`book-container ${page > 0 ? 'open' : ''}`} onClick={handleClick}>
      <div className="book">
        {/* Back Cover / Final Page (Page 3) */}
        <div className="book-back">
          <div className={`book-content ${page === 3 ? 'visible' : ''} question-container`}>
            {answer === 'yes' ? (
              <h2 className="book-message success-message">Demak ish bajarildi! )</h2>
            ) : (
              <>
                <h2 className="book-message">Did I make your day?</h2>
                {answer === 'no' && <p className="error-message">Incorrect answer! Yana o'ylab ko'ring :)</p>}
                <div className="buttons-container">
                  <button className="btn-yes" onClick={handleYes}>Yes</button>
                  <button className="btn-no" onClick={handleNo}>No</button>
                </div>
              </>
            )}
          </div>
        </div>

        {/* Second Internal Page (Page 2 - Images) */}
        <div className={`book-page ${page >= 3 ? 'flipped' : ''}`} style={{ zIndex: 2 }}>
          <div className="book-page-front">
            <div className={`book-content ${page === 2 ? 'visible' : ''}`}>
              <div className="notes-container">
                <div className="note note-1">
                  <img src="/1.jpg" alt="Note 1" />
                </div>
                <div className="note note-2">
                  <img src="/2.jpg" alt="Note 2" />
                </div>
                <div className="note note-3">
                  <img src="/3.jpg" alt="Note 3" />
                </div>
                <div className="note note-4">
                  <img src="/4.jpg" alt="Note 4" />
                </div>
              </div>
            </div>
          </div>
          <div className="book-page-back"></div>
        </div>

        {/* First Internal Page (Page 1 - Text) */}
        <div className={`book-page ${page >= 2 ? 'flipped' : ''}`} style={{ zIndex: 3 }}>
          <div className="book-page-front">
            <div className={`book-content ${page === 1 ? 'visible' : ''}`}>
              <h2 className="book-message text-page">
                Hamma narsani bir kunni o'zida hal qilish shart emas. Umid qilamanki bugun unaqa bo'lmaydi va kunni yaxshi kayfiyatda o'tkazasiz.
              </h2>
            </div>
          </div>
          <div className="book-page-back"></div>
        </div>
        
        {/* Front Cover */}
        <div className={`book-cover ${page >= 1 ? 'flipped' : ''}`} style={{ zIndex: 4 }}>
          <div className="book-cover-front">
            <img src="/book-cover.png?v=4" alt="Book Cover" className="cover-image" />
          </div>
          <div className="book-cover-inside"></div>
        </div>
      </div>
    </div>
  );
}
