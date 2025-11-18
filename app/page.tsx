"use client"

import { useState, useEffect, useCallback, useRef } from "react"
import { Button } from "@/components/ui/button"
import { Input } from "@/components/ui/input"
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from "@/components/ui/card"

interface ClassicalSong {
  title: string
  composer: string
  url: string
}

const classicalMusicList: ClassicalSong[] = [
  { title: "Symphony No.5 I", composer: "Beethoven", url: "https://www.youtube.com/watch?v=_4IRMYuE1hI" },
  { title: "Tristesse Etude", composer: "Chopin", url: "https://www.youtube.com/watch?v=rGuUj26UubA" },
  { title: "O mio babbino caro", composer: "Puccini", url: "https://www.youtube.com/watch?v=7vCkDnz8Eeo" },
  { title: "O Sole Mio", composer: "di Capua", url: "https://www.youtube.com/watch?v=TkdcoOem-3g" },
  { title: "Honey Pie", composer: "The Beatles", url: "https://www.youtube.com/watch?v=JAgUeN6B_Ys" },
  { title: "Symphony No.9 IV", composer: "Beethoven", url: "https://www.youtube.com/watch?v=t3217H8JppI" },
  { title: "Eine kleine Nachtmusik I", composer: "Mozart", url: "https://www.youtube.com/watch?v=o1FSN8_pp_o" },
  { title: "Radetzky March", composer: "Strauss I", url: "https://www.youtube.com/watch?v=eab_eFtTKFs" },
  { title: "Lute Concerto I", composer: "Vivaldi", url: "https://www.youtube.com/watch?v=GRxofEmo3HA" },
  { title: "Symphony No.5 IV", composer: "Beethoven", url: "https://www.youtube.com/watch?v=fOk8Tm815lE" },
  { title: "Canon in D", composer: "Pachelbel", url: "https://www.youtube.com/watch?v=NlprozGcs80" },
  { title: "Spring I", composer: "Vivaldi", url: "https://www.youtube.com/watch?v=GRxofEmo3HA" },
  { title: "Winter I", composer: "Vivaldi", url: "https://www.youtube.com/watch?v=nGdFHJXciAQ" },
  { title: "Toccata and Fugue", composer: "Bach", url: "https://www.youtube.com/watch?v=ho9rZjlsyYY" },
  { title: "Masterpiece", composer: "Drayton", url: "https://www.youtube.com/watch?v=Rbm6GXllBiw" },
  { title: "Surprise Symphony II", composer: "Haydn", url: "https://www.youtube.com/watch?v=lLjwkamp3lI" },
  { title: "The Vengeance of Hell Boils in My Heart", composer: "Mozart", url: "https://www.youtube.com/watch?v=YuBeBjqKSGQ" },
  { title: "Pledge to HRH", composer: "Dhamabutra", url: "https://www.youtube.com/watch?v=WJ6FGvJHR8Y" },
  { title: "William Tell Overture", composer: "Rossini", url: "https://www.youtube.com/watch?v=c7O91GDWGPU" },
  { title: "Die Fledermaus Overture", composer: "Strauss II", url: "https://www.youtube.com/watch?v=qLAR5cCNK2w" },
  { title: "Can-Can", composer: "Offenbach", url: "https://www.youtube.com/watch?v=4Diu2N8TGKA" },
  { title: "The Swan", composer: "Saint-Saëns", url: "https://www.youtube.com/watch?v=3qrKjywjo7Q" },
  { title: "Habanera", composer: "Bizet", url: "https://www.youtube.com/watch?v=KJ_HHRJf0xg" },
  { title: "Piano Concerto No.1 I", composer: "Tchaikovsky", url: "https://www.youtube.com/watch?v=BWerj8FcprM" },
  { title: "Flight of the Bumblebee", composer: "Rimsky-Korsakov", url: "https://www.youtube.com/watch?v=aYAJopwEYv8" },
  { title: "One Fine Day", composer: "Puccini", url: "https://www.youtube.com/watch?v=bZMh86QT-nM" },
  { title: "Entrance of the Gladiators", composer: "Fučík", url: "https://www.youtube.com/watch?v=_B0CyOAO8y0" },
  { title: "Vocalise", composer: "Rachmaninov", url: "https://www.youtube.com/watch?v=2uMzthU67Vs" },
  { title: "Charlie Rutlage", composer: "Ives", url: "https://www.youtube.com/watch?v=jvKXW8I9qYc" },
  { title: "Pierrot Lunaire", composer: "Schoenberg", url: "https://www.youtube.com/watch?v=bd2cBUJmDr8" },
  { title: "The Rite of Spring", composer: "Stravinsky", url: "https://www.youtube.com/watch?v=EkwqPJZe8ms" },
  { title: "Sonata No.7", composer: "Prokofiev", url: "https://www.youtube.com/watch?v=JeJPbMZfLhE" },
  { title: "China Gates", composer: "Adams", url: "https://www.youtube.com/watch?v=7KQFpsWDoUg" },
  { title: "The Map", composer: "Tan Dun", url: "https://www.youtube.com/watch?v=FJwCKCUrJUQ" },
]

export default function ClassicalMusicGame() {
  const [currentSong, setCurrentSong] = useState<ClassicalSong | null>(null)
  const [userAnswer, setUserAnswer] = useState("")
  const [isPlaying, setIsPlaying] = useState(false)
  const [showAnswer, setShowAnswer] = useState(false)
  const [feedback, setFeedback] = useState<string | null>(null)
  const [score, setScore] = useState(0)
  const [attempts, setAttempts] = useState(0)
  const [isChoiceMode, setIsChoiceMode] = useState(true)
  const [choices, setChoices] = useState<ClassicalSong[]>([])
  const [selectedChoice, setSelectedChoice] = useState<string | null>(null)
  const [guessTime, setGuessTime] = useState(10)
  const [randomStartTime, setRandomStartTime] = useState(30)
  const audioRef = useRef<HTMLAudioElement | null>(null)

  const playRandomSong = () => {
    const randomIndex = Math.floor(Math.random() * classicalMusicList.length)
    const selectedSong = classicalMusicList[randomIndex]
    
    // Generate random start time between 30 and 120 seconds
    const startTime = Math.floor(Math.random() * 91) + 30 // Random between 30-120 seconds
    setRandomStartTime(startTime)
    
    setCurrentSong(selectedSong)
    setUserAnswer("")
    setShowAnswer(false)
    setFeedback(null)
    setSelectedChoice(null)
    setIsPlaying(true)

    // Generate 4 choices for multiple choice mode
    if (isChoiceMode) {
      const otherSongs = classicalMusicList.filter((_, index) => index !== randomIndex)
      const shuffled = otherSongs.sort(() => Math.random() - 0.5)
      const wrongChoices = shuffled.slice(0, 3)
      const allChoices = [selectedSong, ...wrongChoices].sort(() => Math.random() - 0.5)
      setChoices(allChoices)
    }

    // Create audio element for YouTube (using embed)
    if (audioRef.current) {
      audioRef.current.pause()
    }

    // Play for the specified guess time
    setTimeout(() => {
      setIsPlaying(false)
    }, guessTime * 1000)
  }

  const checkAnswer = () => {
    if (!currentSong) return

    if (isChoiceMode) {
      if (!selectedChoice) {
        setFeedback("Please select an answer!")
        return
      }
      
      setAttempts(attempts + 1)
      
      if (selectedChoice === `${currentSong.title} - ${currentSong.composer}`) {
        setFeedback("✅ Correct!")
        setScore(score + 1)
      } else {
        setFeedback("❌ Incorrect. Try again or reveal the answer!")
      }
    } else {
      if (!userAnswer.trim()) {
        setFeedback("Please enter your answer!")
        return
      }

      const answer = userAnswer.toLowerCase().trim()
      const titleMatch = currentSong.title.toLowerCase().includes(answer) || answer.includes(currentSong.title.toLowerCase())
      const composerMatch = currentSong.composer.toLowerCase().includes(answer) || answer.includes(currentSong.composer.toLowerCase())

      setAttempts(attempts + 1)

      if (titleMatch || composerMatch) {
        setFeedback("✅ Correct!")
        setScore(score + 1)
      } else {
        setFeedback("❌ Incorrect. Try again or reveal the answer!")
      }
    }
  }

  const revealAnswer = () => {
    setShowAnswer(true)
    setFeedback(null)
  }

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === "Enter") {
      checkAnswer()
    }
  }

  return (
    <div className="flex flex-col items-center justify-center min-h-screen bg-gradient-to-br from-purple-100 to-blue-100 p-4">
      <Card className="w-full max-w-2xl shadow-lg">
        <CardHeader>
          <CardTitle className="text-3xl font-bold text-center">🎵 Classical Music Guessing Game</CardTitle>
          <CardDescription className="text-center">
            Listen to a {guessTime}-second clip and guess the music title or composer!
          </CardDescription>
        </CardHeader>
        <CardContent className="space-y-6">
          {/* Score Display */}
          <div className="flex justify-between text-lg font-semibold">
            <span>Score: {score}/{attempts}</span>
            <span>Success Rate: {attempts > 0 ? ((score / attempts) * 100).toFixed(0) : 0}%</span>
          </div>

          {/* Guess Time Adjustment */}
          <div className="space-y-2 bg-blue-50 p-4 rounded-lg">
            <div className="flex items-center justify-between">
              <label className="text-sm font-medium">⏱️ Guess Time (seconds):</label>
              <span className="text-lg font-bold text-blue-600">{guessTime}s</span>
            </div>
            <div className="flex items-center gap-3">
              <Input
                type="number"
                min="3"
                max="60"
                value={guessTime}
                onChange={(e) => setGuessTime(Math.max(3, Math.min(60, parseInt(e.target.value) || 10)))}
                className="w-24 text-center"
                disabled={isPlaying}
              />
              <input
                type="range"
                min="3"
                max="60"
                value={guessTime}
                onChange={(e) => setGuessTime(parseInt(e.target.value))}
                className="flex-1 h-2 bg-blue-200 rounded-lg appearance-none cursor-pointer accent-blue-600"
                disabled={isPlaying}
              />
              <Button
                onClick={() => setGuessTime(10)}
                variant="outline"
                size="sm"
                disabled={isPlaying}
              >
                Reset
              </Button>
            </div>
            <p className="text-xs text-gray-600">Adjust how long each song plays (3-60 seconds, default: 10)</p>
          </div>

          {/* Mode Toggle */}
          <div className="flex items-center justify-center gap-3 bg-gray-50 p-3 rounded-lg">
            <span className="text-sm font-medium">Mode:</span>
            <Button
              onClick={() => setIsChoiceMode(!isChoiceMode)}
              variant={isChoiceMode ? "default" : "outline"}
              size="sm"
            >
              Multiple Choice
            </Button>
            <Button
              onClick={() => setIsChoiceMode(!isChoiceMode)}
              variant={!isChoiceMode ? "default" : "outline"}
              size="sm"
            >
              Text Input
            </Button>
          </div>

          {/* Play Button */}
          <div className="text-center">
            <Button
              onClick={playRandomSong}
              size="lg"
              className="w-full bg-purple-600 hover:bg-purple-700"
              disabled={isPlaying}
            >
              {isPlaying ? "🎵 Playing..." : "🎲 Play Random Song"}
            </Button>
          </div>

          {/* Hidden Audio Player - plays during quiz */}
          {currentSong && isPlaying && (
            <div className="hidden">
              <iframe
                width="0"
                height="0"
                src={`${currentSong.url.replace("watch?v=", "embed/")}?autoplay=1&start=${randomStartTime}`}
                allow="autoplay; encrypted-media"
              />
            </div>
          )}

          {/* Input Section */}
          {currentSong && !isPlaying && (
            <div className="space-y-4">
              {isChoiceMode ? (
                /* Multiple Choice Mode */
                <div className="space-y-2">
                  <label className="text-sm font-medium">Select the correct answer:</label>
                  <div className="grid grid-cols-1 gap-3">
                    {choices.map((choice, index) => {
                      const choiceKey = `${choice.title} - ${choice.composer}`
                      return (
                        <Button
                          key={index}
                          onClick={() => setSelectedChoice(choiceKey)}
                          variant={selectedChoice === choiceKey ? "default" : "outline"}
                          className={`h-auto py-4 px-4 text-left justify-start ${
                            selectedChoice === choiceKey 
                              ? "bg-blue-600 hover:bg-blue-700 text-white" 
                              : "hover:bg-gray-100"
                          }`}
                          disabled={showAnswer}
                        >
                          <div>
                            <div className="font-semibold">{choice.title}</div>
                            <div className="text-sm opacity-80">by {choice.composer}</div>
                          </div>
                        </Button>
                      )
                    })}
                  </div>
                </div>
              ) : (
                /* Text Input Mode */
                <div className="space-y-2">
                  <label className="text-sm font-medium">Your Answer (Title or Composer):</label>
                  <Input
                    type="text"
                    placeholder="Type the music title or composer name..."
                    value={userAnswer}
                    onChange={(e) => setUserAnswer(e.target.value)}
                    onKeyPress={handleKeyPress}
                    className="w-full"
                    disabled={showAnswer}
                  />
                </div>
              )}

              {/* Action Buttons */}
              <div className="flex gap-3">
                <Button
                  onClick={checkAnswer}
                  className="flex-1 bg-blue-600 hover:bg-blue-700"
                  disabled={showAnswer}
                >
                  Submit Answer
                </Button>
                <Button
                  onClick={revealAnswer}
                  variant="outline"
                  className="flex-1"
                  disabled={showAnswer}
                >
                  Reveal Answer
                </Button>
              </div>

              {/* Feedback */}
              {feedback && (
                <div className={`p-4 rounded-lg text-center font-semibold ${
                  feedback.includes("✅") ? "bg-green-100 text-green-800" : "bg-red-100 text-red-800"
                }`}>
                  {feedback}
                </div>
              )}

              {/* Answer Display */}
              {showAnswer && (
                <div className="p-4 bg-yellow-50 border-2 border-yellow-400 rounded-lg">
                  <h3 className="font-bold text-lg mb-2">Answer:</h3>
                  <p className="text-md">
                    <strong>Title:</strong> {currentSong.title}
                  </p>
                  <p className="text-md">
                    <strong>Composer:</strong> {currentSong.composer}
                  </p>
                  
                  {/* YouTube Video Player - Shows after answer is revealed */}
                  <div className="mt-4">
                    <iframe
                      width="100%"
                      height="315"
                      src={`${currentSong.url.replace("watch?v=", "embed/")}?start=${randomStartTime}`}
                      allow="encrypted-media"
                      className="rounded-lg"
                    />
                  </div>
                </div>
              )}
            </div>
          )}

          {/* Instructions */}
          {!currentSong && (
            <div className="bg-blue-50 p-4 rounded-lg">
              <h3 className="font-bold mb-2">How to Play:</h3>
              <ol className="list-decimal list-inside space-y-1 text-sm">
                <li>Adjust the guess time (default 10 seconds)</li>
                <li>Choose your mode: Multiple Choice or Text Input</li>
                <li>Click "Play Random Song" to start</li>
                <li>Listen to the {guessTime}-second clip</li>
                <li>
                  {isChoiceMode 
                    ? "Select one of the 4 choices" 
                    : "Type the music title OR composer name"}
                </li>
                <li>Submit your answer or reveal the answer</li>
                <li>Try to get the highest score!</li>
              </ol>
            </div>
          )}
        </CardContent>
      </Card>
    </div>
  )
}

