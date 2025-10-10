import React from 'react'
import { createRoot } from 'react-dom/client'
import { createBrowserRouter, RouterProvider } from 'react-router-dom'
import App from './pages/App'
import Datasets from './pages/Datasets'
import Training from './pages/Training'
import Models from './pages/Models'

const router = createBrowserRouter([
  { path: '/', element: <App /> },
  { path: '/datasets', element: <Datasets /> },
  { path: '/training', element: <Training /> },
  { path: '/models', element: <Models /> },
])

createRoot(document.getElementById('root')!).render(
  <React.StrictMode>
    <RouterProvider router={router} />
  </React.StrictMode>
)
