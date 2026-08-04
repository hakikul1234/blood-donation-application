export const getStoredToken = () => {
  return localStorage.getItem('token')
}

export const getStoredUser = () => {
  const user = localStorage.getItem('user')
  return user ? JSON.parse(user) : null
}

export const setStoredToken = (token) => {
  localStorage.setItem('token', token)
}

export const setStoredUser = (user) => {
  localStorage.setItem('user', JSON.stringify(user))
}

export const clearStorage = () => {
  localStorage.removeItem('token')
  localStorage.removeItem('user')
}
