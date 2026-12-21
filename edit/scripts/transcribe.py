import whisper, json, sys
m = whisper.load_model('small.en')
r = m.transcribe('/home/user/work/audio16k.wav', language='en', word_timestamps=True, condition_on_previous_text=False, verbose=False)
json.dump(r, open('/home/user/work/transcript.json','w'))
print('done')
